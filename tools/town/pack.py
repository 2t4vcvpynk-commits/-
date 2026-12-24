# three small pictures: tw_a = open sky (amount, lean x, lean z), tw_s = night light colour, tw_d = where it comes from
import numpy as np,os,sys;T=sys.argv[1];from PIL import Image;from scipy.ndimage import gaussian_filter as G
Z=np.load('vol_'+T+'.npz');val=Z['val'].astype('f4');O='/home/user/-/public/onope/town/';os.makedirs(O,exist_ok=True)
def fill(a,sg):
    out=np.zeros_like(a)
    for k in range(8):
        v=val[k];A=a[k]*v[...,None];r=None
        for s in(sg,1.2,3,8,30):
            w=G(v,s)[...,None];b=np.stack([G(A[...,c],s) for c in range(a.shape[-1])],-1)/np.maximum(w,1e-4);r=b if r is None else np.where(ok,r,b);n=w>.12;ok=n if s==sg else ok|n
        out[k]=r
    return out
at=lambda a:np.concatenate([np.concatenate(list(a[i*4:i*4+4]),1) for i in range(2)],0)
sk=fill(np.concatenate([Z['c0'][...,None],Z['m1'][...,[0,2]]],-1),.7);S=Z['S'];D=Z['D'];lim=16;lu=S@np.array([.3,.5,.2]);kk=np.minimum(1,lim/np.maximum(lu,1e-6))[...,None];q=fill(np.concatenate([S*kk,D*kk],-1),.55);S,D=q[...,:3],q[...,3:]
D=D/np.maximum(S@np.array([.3,.5,.2]),1e-4)[...,None]
def sv(n,a,Q):Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1')).save(O+n+'.webp',quality=Q,method=6);print(n,a.shape,os.path.getsize(O+n+'.webp')//1024,'KB')
sv(T+'_a',at(np.concatenate([sk[...,:1]*2,sk[...,1:]*2+.5],-1)),90);sv(T+'_s',at(np.sqrt(np.maximum(S,0)/lim)),90);sv(T+'_d',at(D*.5+.5),86)
