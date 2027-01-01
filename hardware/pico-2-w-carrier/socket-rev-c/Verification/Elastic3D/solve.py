"""Small-deformation 3-D linear elastostatics on half socket frames. Units mm, E=1."""
from pathlib import Path
import gzip,io,hashlib
import numpy as np, scipy.sparse as sp, sys, time, trimesh, shapely as sh
import shapely.affinity
from scipy.spatial import Delaunay
from chol import cholmod
def shape(file,side):
 raw=gzip.decompress(Path(file).read_bytes())
 print("STL SHA-256",hashlib.sha256(raw).hexdigest(),flush=True)
 m=trimesh.load(io.BytesIO(raw),file_type="stl")
 assert m.is_volume
 thick=round(float(m.bounds[1,2]),4)
 c=thick>5
 roof=round(float(np.unique(m.vertices[:,2])[1]),4)
 outline=sh.union_all([sh.Polygon(f[:,:2]) for f in m.triangles if (f[:,2]==0).all()])
 if c:outline=sh.affinity.scale(outline,-1,1,origin=(0,0))
 if side=='left':outline=sh.affinity.scale(outline,-1,1,origin=(0,0))
 p=outline.intersection(sh.box(0,-30,32,30)).simplify(.005,preserve_topology=True)
 p=sh.set_precision(p,.0001)
 pp=[p];levels=[0.,thick]
 if c and side=='right':
  pp.append(p.difference(sh.box(8.6,-2.43,18.6,4.97)))
  levels=[0.,roof,thick]
 levels=np.array(levels)
 return levels,pp,m.volume

def mesh(file,side,h,hz):
 levels,pp,V=shape(file,side)
 combined=sh.union_all(pp)
 lines=sh.union_all([p.boundary for p in pp])
 pts=[]
 for g in sh.get_parts(lines):
  coords=np.array(g.coords)
  for a,b in zip(coords[:-1],coords[1:]):
   n=int(np.ceil(np.linalg.norm(b-a)/h))
   pts.extend([a+(b-a)*i/n for i in range(n)])
 boundary=np.unique(np.round(pts,8),axis=0)
 b=combined.difference(lines.buffer(.58*h))
 X,Y=np.mgrid[0:20:h,-14:29:h*np.sqrt(3)/2];X[:,1::2]+=h/2
 sel=sh.contains_xy(b,X,Y)
 p=np.vstack([boundary,np.column_stack((X[sel],Y[sel]))])
 triangles=Delaunay(p).simplices
 tv=p[triangles];a=np.linalg.det(tv[:,1:]-tv[:,0:1])/2
 triangles=triangles[a>1.e-7];a=a[a>1.e-7]
 cent=p[triangles].mean(axis=1)
 layers=[];z=[];nodecount=0;N=len(p)
 for k,profile in enumerate(pp):
  sel=sh.contains_xy(profile,*cent.T)
  err=abs(a[sel].sum()-profile.area)
  assert err<.002,(err,k,a[sel].sum(),profile.area)
  n=round((levels[k+1]-levels[k])/hz)
  n=max(n,1)
  dz=(levels[k+1]-levels[k])/n
  layers.append((triangles[sel],a[sel],dz,n))
  z.extend(levels[k]+np.arange(n)*dz)
 z=np.r_[z,levels[-1]]
 used=np.zeros((len(z),N),dtype=bool);first=0
 for t,a,dz,n in layers:
  used[first:first+n+1,np.unique(t)]=True
  first+=n
 ids=-np.ones_like(used,dtype=int);ids[used]=np.arange(used.sum())
 zi,xi=np.where(used);xyz=np.column_stack((p[xi],z[zi]))
 return layers,p,ids,xyz,xi<len(boundary),V,levels

def wedge(xy,t,a,dz,nu):
 """Isotropic six-node triangular prisms, degree-2 triangular and 2-point Gauss line rules."""
 T=len(t);coord=xy[t]
 db=np.roll(coord,-1,axis=1)-np.roll(coord,1,axis=1)
 gx=db[:,:,1]/(2*a[:,None]);gy=-db[:,:,0]/(2*a[:,None])
 G=.5/(1+nu);lam=2*G*nu/(1-2*nu)
 D=np.diag([2*G]*3+[G]*3);D[:3,:3]+=lam
 ke=np.zeros((T,18,18))
 for q in [.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]:
  dx=np.hstack([gx*(1-q),gx*q]);dy=np.hstack([gy*(1-q),gy*q])
  for j in range(3):
   N=np.full(3,1/6);N[j]=2/3
   dzf=np.r_[-N,N]/dz
   B=np.zeros((T,6,18))
   B[:,0,0::3]=dx;B[:,1,1::3]=dy;B[:,2,2::3]=dzf
   B[:,3,0::3]=dy;B[:,3,1::3]=dx
   B[:,4,0::3]=dzf;B[:,4,2::3]=dx
   B[:,5,1::3]=dzf;B[:,5,2::3]=dy
   ke+=(B.transpose((0,2,1))@D@B)*((a*dz/6)[:,None,None])
 # Check each wedge has no spurious translational stiffness
 assert np.max(abs(ke.sum(axis=2)))<1.e-8
 return ke

def stiffness(layers,p,ids,num,nu):
 first=0;Ks=[];numelem=0
 for t,a,dz,n in layers:
  ke=wedge(p,t,a,dz,nu)
  numelem+=n*len(t)
  for i in range(n):
   idx=np.hstack([ids[first+i,t],ids[first+i+1,t]])
   assert idx.min()>=0
   dof=(3*idx[:,:,None]+np.arange(3)).reshape(-1,18).astype('i')
   r=np.repeat(dof,18,axis=1).ravel();col=np.tile(dof,(1,18)).ravel()
   Ks.append(sp.coo_matrix((ke.ravel(),(r,col)),shape=(num*3,num*3)).tocsr())
  first+=n
 while len(Ks)>1:
  Ks=[Ks[i]+Ks[i+1] if i+1<len(Ks) else Ks[i] for i in range(0,len(Ks),2)]
 return Ks[0],numelem

def strains(layers,p,ids,v):
 """Tensile principal strain at each wedge centroid in predefined regions."""
 first=0;centres=[];peaks=[]
 for t,a,dz,n in layers:
  coord=p[t]
  db=np.roll(coord,-1,axis=1)-np.roll(coord,1,axis=1)
  gx=db[:,:,1]/(2*a[:,None]);gy=-db[:,:,0]/(2*a[:,None])
  for i in range(n):
   va=v[ids[first+i,t]];vb=v[ids[first+i+1,t]]
   vv=(va+vb)*.5
   dx=np.einsum('ij,ijk->ik',gx,vv)
   dy=np.einsum('ij,ijk->ik',gy,vv)
   dzg=(vb-va).mean(axis=1)/dz
   grad=np.stack([dx,dy,dzg],axis=1)
   eps=(grad+grad.transpose(0,2,1))/2
   centres.append(coord.mean(axis=1));peaks.append(np.linalg.eigvalsh(eps)[:,-1])
  first+=n
 x,y=np.vstack(centres).T;peak=np.hstack(peaks)
 regions={'root':(x>8.8)&(y>=18.),'pocket':(x>9.)&(y>=-3.5)&(y<=6.)}
 for label,m in regions.items():
  print('Tensile centroid strain',label,'max_pct',round(100*peak[m].max(),5),'p99_pct',round(100*np.percentile(peak[m],99),5),flush=True)

def test(file,side,h,hz,nu=.35):
 start=time.time()
 layers,p,idx,xyz,boundary,volume,levels=mesh(file,side,h,hz)
 num=len(xyz)
 print(Path(file).name,side,h,hz,'nodes',num,'thickness',levels[-1],flush=True)
 K,ne=stiffness(layers,p,idx,num,nu)
 x,y,z=xyz.T
 axis=np.flatnonzero((x<.00001)&(z<.00001))
 fixed=np.r_[3*np.flatnonzero(x<.00001),3*axis[np.argmin(y[axis])]+1,3*axis[np.argmin(y[axis])]+2,3*axis[np.argmax(y[axis])]+2]
 free=np.ones(num*3,bool);free[fixed]=False
 K=K[free,:][:,free].tocsc()
 print('elements',ne,'DOF',K.shape[0],'assembly s',round(time.time()-start,2),flush=True)
 solve,close=cholmod(K)
 print('factor s',round(time.time()-start,2),flush=True)
 # Rigid strip, frictionless unilateral side contact. Z=0 on nominal top face.
 jj=np.flatnonzero(boundary&(((x>7.52)&(x<7.68)&(y<23))|((x>9.1)&(x<10.54)&(y<23))))
 xc,yc,zc=xyz[jj].T
 s=np.where(xc>9,1.,-1.)
 gap=s*xc-np.where(s>0,10.16,-7.62);gap[abs(gap)<.00008]=0
 dof=free.cumsum()[3*jj]-1
 Z=(25.59-yc)/51.18
 B=s[:,None]*np.column_stack((Z,1-Z,zc-levels[-1]/2))
 C={}
 def grow(active):
  I=np.asarray([i for i in active if i not in C],int)
  if len(I):
   rhs=np.zeros((K.shape[0],len(I)))
   rhs[dof[I],np.arange(len(I))]=s[I]
   ans=solve(rhs)
   assert np.max(abs(K@ans-rhs))<1.e-6
   C.update(zip(I,(ans[dof]*s[:,None]).T))
 groups=[np.flatnonzero((s<0)&(gap<.001)),np.flatnonzero((s>0)&(gap<gap.min()+.003))]
 active0=[]
 for k,g in enumerate(groups):
  for yy in ([yc[g].min(),yc[g].max()] if k==0 else [yc[g].max()]):
   for zz in [0.,levels[-1]]:
    active0.append(g[np.argmin(abs(yc[g]-yy)+abs(zc[g]-zz))])
 def contact(target,seed=None):
  active=list(active0 if seed is None else seed)
  u=np.nan_to_num(target).astype(float)
  cols=np.flatnonzero(np.isnan(target))
  d=gap-B@u
  for it in range(600):
   grow(active)
   U=np.column_stack([C[i] for i in active])
   m=U[active]
   r=B[np.ix_(active,cols)]
   mm=np.block([[m,-r],[-r.T,np.zeros((len(cols),len(cols)))]])
   a=np.linalg.solve(mm,np.r_[-d[active],np.zeros(len(cols))])
   lam=a[:len(active)];u[cols]=a[len(active):]
   g=gap+U@lam-B@u
   if lam.min()<-1e-10:
    active.pop(np.argmin(lam))
    continue
   if g.min()<-1e-8:
    active.append(np.argmin(g))
    continue
   f=np.zeros(len(jj));f[active]=lam
   assert np.min(g)>-1e-8 and np.min(f)>-1e-9 and np.max(abs(f*g))<1e-8
   rhs=np.zeros(K.shape[0]);rhs[dof]=s*f
   v=np.zeros(num*3)
   v[free]=solve(rhs);v=v.reshape(num,3)
   assert abs(v[free.reshape(num,3)]@rhs+f@gap-(B.T@f)@u)<1.e-9
   if len(cols)==3:strains(layers,p,idx,v)
   patch=(x>10.2)&(y>-.8)&(y<3.3)
   dz=v[patch,2]
   force=B.T@f
   print('tip/USB/roll',u.round(7),'N/E*1e6 grip',round(f[s>0].sum()*1e6,4),'tip',round(force[0]*1e6,4),'contacts',len(active),'pad Y',round(np.average(yc[s>0],weights=f[s>0]),4),'C1 deltaZ envelope',np.round([dz.min(),dz.max()],5),'s',round(time.time()-start,2),flush=True)
   return active,u
  raise ArithmeticError('contact failed to converge')
 print('3D free-roll contact, equilibrium then 0.50 mm splay')
 base,u=contact([np.nan]*3)
 opened,_=contact([u[0]+.50,np.nan,np.nan])
 print('3D upright contact, equilibrium then 0.50 mm splay')
 _,u=contact([np.nan,np.nan,0.],base)
 contact([u[0]+.50,np.nan,0.],opened)
 close()
if __name__=='__main__':
 for rev in sys.argv[1].split(','):
  if rev not in ('A','C'):raise ValueError(rev)
  file=Path(__file__).resolve().parent/('input_'+rev+'.stl.gz')
  for side in sys.argv[2].split(','):
   if side not in ('right','left'):raise ValueError(side)
   test(file,side,*map(float,sys.argv[3:]))
