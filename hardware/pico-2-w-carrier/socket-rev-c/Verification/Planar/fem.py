from spring import *
from scipy.spatial import Delaunay
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
import sys
def mesh(rev,h):
 p=sh.set_precision(shape(rev),0.0001).simplify(min(.011,h*.07),preserve_topology=True)
 boundary=[]
 for ring in [p.exterior,*p.interiors]:
  pts=np.array(ring.coords)
  boundary.extend([a+(b-a)*i/n for a,b in zip(pts[:-1],pts[1:]) for n in [int(np.ceil(np.linalg.norm(b-a)/h))] for i in range(n)])
 boundary=np.array(boundary)
 cut=p.buffer(-.60*h)
 xy0=np.mgrid[0.:14:h,-14.:29:h*np.sqrt(3)/2]
 xy0[0,:,::2]+=h/2
 xy=xy0[:,sh.contains_xy(cut,*xy0)].T
 v=np.vstack((boundary,xy))
 t=Delaunay(v).simplices
 tri=v[t]
 t=t[sh.contains_xy(p,*tri.mean(axis=1).T)]
 tri=v[t]
 area=np.linalg.det(tri[:,1:]-tri[:,0:1])/2
 assert abs(area.sum()-p.area)<0.0001,(area.sum(),p.area)
 t=t[area>1e-10];area=area[area>1e-10];assert len(np.unique(t))==len(v)
 return v,t,area,len(boundary)
def fem(rev,h,nu=.35,width=2.54):
 pts,tris,area,nb=mesh(rev,h)
 N=len(pts)
 T=len(tris)
 idmat=(2*tris[:,:,None]+np.arange(2)).reshape(T,6)
 v=pts[tris]
 db=np.roll(v,-1,axis=1)-np.roll(v,1,axis=1)
 gx=db[:,:,1]/(2*area[:,None])
 gy=-db[:,:,0]/(2*area[:,None])
 b=np.zeros((T,3,6))
 b[:,0,::2]=gx;b[:,1,1::2]=gy;b[:,2,::2]=gy;b[:,2,1::2]=gx
 mat=np.array([[1,nu,0],[nu,1,0],[0,0,(1-nu)*.5]])/(1-nu**2)
 thickness=np.full(T,4.8 if rev=='A' else 6.8)
 if rev=='C' and getenv('SIDE','right')=='right':
  x0,y0=v.mean(axis=1).T
  r=1.20
  dy=np.abs(y0-1.27)
  mask=(x0>8.60)&(dy<3.70)
  thickness[mask]=3.-np.sqrt(np.maximum(0,r**2-np.maximum(0,dy[mask]-2.5)**2))
 ke=(b.transpose((0,2,1))@mat@b)*(area*thickness)[:,None,None]
 K=coo_matrix((ke.ravel(),(np.repeat(idmat,6,axis=1).ravel(),np.tile(idmat,(1,6)).ravel())),shape=(N*2,N*2)).tocsc()
 x,y=pts[:nb].T
 free=np.ones(2*N,dtype=bool)
 axis=np.flatnonzero(x<.00001)
 free[axis*2]=False
 free[axis[np.argmax(y[axis])]*2+1]=False
 lu=splu(K[free,:][:,free])
 ids=np.flatnonzero(((x>7.52)&(x<7.68)&(y<23))|((x>9.2)&(x<10.54)&(y<23)))
 nc=len(ids)
 xc,yc=x[ids],y[ids]
 s=np.where(xc>9,+1,-1)
 gap=s*xc-np.where(s>0,7.62+width,-7.62)
 gap[np.abs(gap)<.00008]=0
 dof=free.cumsum()[2*ids]-1
 C=np.zeros((nc,nc))
 known=np.zeros(nc,dtype=bool)
 def grow(I):
  I=np.array([i for i in I if not known[i]],dtype=int)
  if len(I):
   rhs=np.zeros((sum(free),len(I)))
   rhs[dof[I],np.arange(len(I))]=s[I]
   C[:,I]=s[:,None]*lu.solve(rhs)[dof]
   known[I]=True
 Z=(25.59-yc)/51.18
 B=s[:,None]*np.array([Z,1-Z]).T
 ip=np.argmin(gap)
 ineg=np.where(s<0)[0]
 gstart=np.array([ineg[np.argmin(yc[ineg])],ineg[np.argmax(yc[ineg])],ip])
 def solve(fixed):
  active=list(gstart)
  fixed=np.asarray(fixed)
  u=np.nan_to_num(fixed).astype(float)
  cols=np.flatnonzero(np.isnan(fixed))
  d=gap-B@u
  for it in range(200):
   grow(active)
   m=C[np.ix_(active,active)]
   r=B[np.ix_(active,cols)]
   mm=np.block([[m,-r],[-r.T,np.zeros((len(cols),len(cols)))]])
   a=np.linalg.solve(mm,np.r_[-d[active],np.zeros(len(cols))])
   lam=a[:len(active)];u[cols]=a[len(active):]
   g=gap+C[:,active]@lam-B@u
   if lam.min() < -1e-10:
    active.pop(np.argmin(lam))
    continue
   if g.min() < -1e-8:
    active.append(np.argmin(g))
    continue
   f=np.zeros(nc);f[active]=lam
   assert np.min(g)>-1e-8 and np.min(f)>-1e-9 and np.max(abs(f*g))<1e-8
   return u,B.T@f,sum(f[s>0]),sum(f[s<0]),np.average(yc[s>0],weights=f[s>0])
  raise ArithmeticError('active set not converged')
 print(rev,h,'vertices',N,'triangles',len(tris),'contacts',len(ids))
 u,_,_,_,_=solve([np.nan,np.nan])
 results=[]
 for fixed in [[0,0],[np.nan,np.nan],*[ [u[0]+delta,np.nan] for delta in [.05,.10,.25,.50,1.0]]]:
  z,f,pressure,inner,where=solve(fixed)
  print('ends',z.round(5),'tipforce x1E6',(f*1e6).round(3),'outer N/E x1E6',round(pressure*1e6,3),'inner',round(inner*1e6,3),'pad Y',round(where,4))
  results.append([*z,*f,pressure,inner,where])
 return np.array(results)
if __name__=='__main__':
 for h in list(map(float,sys.argv[1:])) or [.32,.2,.12]:
  a=fem('A',h)
  b=fem('C',h)
  print('C/A pad centred, free, splay loads vs free',b[0,4]/a[0,4],b[1,4]/a[1,4],b[2:,2]/a[2:,2])
