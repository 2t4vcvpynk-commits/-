# the reflections of a room, blurred for rough surfaces: a cosine-power lobe over the sphere
import numpy as np
def dirs(w,h):
    p=(np.arange(w)+.5)/w*2*np.pi;t=((np.arange(h)+.5)/h-.5)*np.pi;P,T=np.meshgrid(p,t);return np.stack([np.cos(T)*np.cos(P),np.sin(T),np.cos(T)*np.sin(P)],-1).astype('f4'),np.cos(T).astype('f4')
def blur(a,w,h,n):
    k=2;s=a[:a.shape[0]//k*k].reshape(a.shape[0]//k,k,a.shape[1]//k,k,3).mean((1,3)).astype('f4');D,W=dirs(s.shape[1],s.shape[0]);O_,_=dirs(w,h);D=D.reshape(-1,3);S=s.reshape(-1,3)*W.reshape(-1,1);W=W.ravel();o=np.zeros((h,w,3),'f4')
    for y in range(h):
        q=np.maximum(O_[y]@D.T,0)**n;o[y]=q@S/np.maximum(q@W,1e-9)[:,None]
    return o
def sheet():pass
