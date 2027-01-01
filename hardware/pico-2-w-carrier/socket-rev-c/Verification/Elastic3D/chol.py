"""Optional ctypes wrapper for the SuiteSparse CHOLMOD real SPD solver, int32 interface."""
import ctypes as ct, ctypes.util
import numpy as np
import scipy.sparse as sp

class _Sparse(ct.Structure):
 _fields_=[('rows',ct.c_size_t),('cols',ct.c_size_t),('nzmax',ct.c_size_t),('p',ct.c_void_p),('i',ct.c_void_p),('nz',ct.c_void_p),('x',ct.c_void_p),('z',ct.c_void_p),('stype',ct.c_int),('itype',ct.c_int),('xtype',ct.c_int),('dtype',ct.c_int),('sorted',ct.c_int),('packed',ct.c_int)]
class _Dense(ct.Structure):
 _fields_=[('rows',ct.c_size_t),('cols',ct.c_size_t),('nzmax',ct.c_size_t),('d',ct.c_size_t),('x',ct.c_void_p),('z',ct.c_void_p),('xtype',ct.c_int),('dtype',ct.c_int)]
def cholmod(A):
 c=ct.CDLL(ctypes.util.find_library('cholmod'))
 for func in ['cholmod_analyze','cholmod_solve']:
  getattr(c,func).restype=ct.c_void_p
 common=ct.create_string_buffer(65536);assert c.cholmod_start(common)
 A=sp.triu(A,format='csc')
 A.sort_indices()
 assert A.indptr.dtype==np.int32 and A.indices.dtype==np.int32 and A.dtype==np.float64
 n=A.shape[0]
 a=_Sparse(n,n,A.nnz,A.indptr.ctypes.data,A.indices.ctypes.data,None,A.data.ctypes.data,None,1,0,1,0,1,1)
 L=ct.c_void_p(c.cholmod_analyze(ct.byref(a),common));assert L
 assert c.cholmod_factorize(ct.byref(a),L,common)
 def solve(b):
  b=np.asfortranarray(b,dtype='d')
  d=_Dense(n,b.size//n,b.size,n,b.ctypes.data,None,1,0)
  x=ct.c_void_p(c.cholmod_solve(0,L,ct.byref(d),common));assert x
  data=_Dense.from_address(x.value)
  assert data.d==n
  sol=np.ctypeslib.as_array(ct.cast(data.x,ct.POINTER(ct.c_double)),shape=(b.size,)).reshape(b.shape,order='F').copy()
  c.cholmod_free_dense(ct.byref(x),common)
  return sol
 def close():
  c.cholmod_free_factor(ct.byref(L),common)
  c.cholmod_finish(common)
 return solve,close
if __name__=='__main__':
 x=sp.random(1000,1000,.01,format='csr');A=(x.T@x+sp.eye(1000)).tocsc()
 b=np.random.random((1000,4));s,d=cholmod(A);print(np.linalg.norm(A@s(b)-b));d()
