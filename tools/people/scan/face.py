import numpy as np
from scipy.interpolate import LinearNDInterpolator
from scipy.spatial import cKDTree
from cfg import c as cfg,C
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x)-a)/(b-a),0,1))
_S={}
# the face patch of the shared picture layout, centre (.5,.69 up)
def fmask(uv):  # 1 in the middle of the face, 0 towards ears and hairline
    x=(uv[:,0]-.5)/.165;y=(uv[:,1]-.665)/.155;return 1-sm(.62,1.0,np.hypot(x,y))
def src(n):
    if n not in _S:
        d=np.load(f'x/{n}.npz');k=d['0k'];uv=d['0uv'];m=(k==1)&(uv[:,1]>.42)&(np.abs(uv[:,0]-.5)<.3);u,ix=np.unique(np.round(uv[m],5),axis=0,return_index=True);p=d['0p'][m][ix];eye=d['eye'].mean(0);_S[n]=(LinearNDInterpolator(u,p-eye),np.abs(d['eye'][0][0]-d['eye'][1][0])/2)
    return _S[n]
def adapt(name,d):
    k=d['0k'];uv=d['0uv'][k==2];d['crop']=np.r_[np.clip(uv.min(0)-.004,0,1),np.clip(uv.max(0)+.004,0,1)] if len(uv) else np.array([0,0,1,1.])
    if name not in C or 'done' in d:return d
    g=cfg(name);s=g['g'][0];eye=d['eye'].mean(0);ctl=None
    p,uv,k=d['0p'],d['0uv'],d['0k'];fm=(k==1)&(uv[:,1]>.45)&(np.abs(uv[:,0]-.5)<.24);w=fmask(uv[fm]);t=np.zeros((fm.sum(),3));tw=np.zeros(fm.sum());ex=0
    for n,q in g['a'].items():
        I,e=src(n);v=I(uv[fm]);ok=np.isfinite(v[:,0]);t[ok]+=q*v[ok];tw[ok]+=q;ex+=q*e
    ok=tw>1e-6;t[ok]/=tw[ok][:,None];dl=np.zeros_like(t);dl[ok]=(t[ok]+eye-p[fm][ok])*w[ok][:,None]*s;P0=p[fm]
    # the face keeps its own size: only the shape leans over
    e0=np.abs(d['eye'][0][0]-d['eye'][1][0])/2;tr=cKDTree(P0)
    eL=[]
    for sg in(1,-1):
        pass
    def field(q,uvq,kq,hw):
        dd,j=tr.query(q,k=6);ww=1/(dd+.0015)**2;r=(dl[j]*(ww/ww.sum(1,keepdims=True))[...,None]).sum(1)*(1-sm(.012,.05,dd[:,0]))[:,None]
        ey=(kq==1)&(uvq[:,1]<.2)&(uvq[:,0]>.17)&(uvq[:,0]<.36)  # eyeballs move whole
        for sg in(1,-1):
            m=ey&(q[:,0]*sg>0)
            if m.any():
                c=np.array([sg*e0,eye[1],eye[2]]);dd2,j2=tr.query(c[None]+[0,0,.008],k=24);r[m]=dl[j2[0]].mean(0)*[1,1,.9]
        return r*np.clip(hw,0,1)[:,None]
    for l in'012':
        q=d[l+'p'];r=field(q,d[l+'uv'],d[l+'k'],d[l+'w'][:,4]*1.0);d[l+'p']=q+r
    # lids a little lower and longer at rest, a hint of the calm eastern eye
    sq=g.get('sq',.35 if g['g'][0]>.5 else .1);d['0p']=d['0p']+d['m_squint']*sq+d['m_blink']*(sq*.22)
    a,b=np.load(f'x/{name}.npz')['0p'],d['0p'];T0=cKDTree(a)
    for l in'12':
        q=np.load(f'x/{name}.npz')[l+'p'];dd,j=T0.query(q,k=3);ww=1/(dd+1e-4);dv=((b-a)[j]*(ww/ww.sum(1,keepdims=True))[...,None]).sum(1);d[l+'p']=q+dv*(d[l+'w'][:,4:5]>.3)
    d['m_blink']=d['m_blink']*(1-sq*.22);d['done']=1
    # normals follow
    for l in'012':
        q,t_=d[l+'p'],d[l+'t'];key=np.round(q*2e4).astype(int);_,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();fn=np.cross(q[t_[:,1]]-q[t_[:,0]],q[t_[:,2]]-q[t_[:,0]]);N=np.zeros((inv.max()+1,3))
        for a_ in range(3):np.add.at(N,inv[t_[:,a_]],fn)
        nn=N[inv];nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-12);h=(d[l+'w'][:,4]>.5)&(d[l+'k']==1);d[l+'n']=np.where(h[:,None],nn,d[l+'n'])
    return d
