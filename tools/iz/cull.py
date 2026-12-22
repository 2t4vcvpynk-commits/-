# m.npz -> keep.npy + dist: triangles somebody can see from where people can stand
import bpy,numpy as np,time,multiprocessing as mp
from mathutils.bvhtree import BVHTree
from mathutils import Vector
t0=time.time();Z=np.load('m.npz');T=Z['T'].astype('f8');g=Z['g'];T=T+Z['piv'][g][:,None];gl=Z['q'][:,4]>0;n=len(T)
st=(g<3)&~gl;bvh=BVHTree.FromPolygons(T[st].reshape(-1,3).tolist(),np.arange(st.sum()*3).reshape(-1,3).tolist())
xz=[]
xz+=[(x,z) for x in(-6.3,-5.4,-4.3,-3.2,-2.3,-1.2,-.1,.9,2,3,4,5.1) for z in(-2.35,-1.6)]+[(-6.55,-3.4),(4.95,-3.4),(-6.55,-4.2),(4.95,-4.2)]
xz+=[(x,z) for x in(-6.3,-5.2,-3.9,-2.6,-1.3,0,1.3,2.6,3.9,5.0,6.2) for z in(-4.7,-5.45)]+[(x,-7.75) for x in(-6.0,-4.7,-3.3,-2,-.6,.7,2,3.3,4.6,5.0)]+[(-5.5,-6.5),(-6.1,-7.2),(4.5,-6.5),(4.3,-8.15),(3,-8.15),(5,-8.15)]
xz+=[(x,z) for x in(5.9,6.55) for z in(-6.3,-7.5,-8.7,-9.75)]
xz+=[(x,z) for x in(-6.4,-5.2,-4.2,-3.3,-2.3,-1.3,-.4,.6,1.6) for z in(-8.55,-10.05)]+[(a+s*.6,z) for a in(-3.6,-1.55,.5,2.55) for s in(-1,0,1) for z in(-6.2,-6.7)]+[(x,-4.3) for x in(-3.3,-2.1,-.9,.3)]
xz+=[(7.4,-5.3),(7.4,-6.6),(8.05,-5.9),(8.0,-5.3),(7.6,-9.2),(7.5,-8.4),(9.7,-7.9),(9.75,-9.8),(8.2,-9.9),(9.7,-9.0),(8.1,-8.0)]
C=np.array([(x,y+(.4 if x<2 and z<-8.3 else 0),z) for y in(1.0,1.62,2.0) for x,z in xz])
nr=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);ar=np.linalg.norm(nr,axis=1);nr/=np.maximum(ar,1e-12)[:,None];c=T.mean(1)
def run(R):
    a,b=R;vis=np.zeros(b-a,bool);md=np.full(b-a,9.,'f4');d=C[None]-c[a:b,None];ds=np.linalg.norm(d,axis=2);fc=(d*nr[a:b,None]).sum(2)>0;o=np.argsort(np.where(fc,ds,99),axis=1)
    for i in range(b-a):
        f=a+i
        if ar[f]<1e-11:continue
        if g[f]>=3 or gl[f]:vis[i]=True;md[i]=ds[i,o[i,0]];continue
        big=ar[f]>.02;pts=[c[f]]+([T[f,k]*w+c[f]*(1-w) for k in range(3) for w in((.9,.5) if big else (.85,))] if ar[f]>4e-5 else [])
        for j in o[i,:(200 if big else 70)]:
            if not fc[i,j]:break
            h=False
            for p in pts:
                p=Vector(p+nr[f]*.0012);v=Vector(C[j])-p;L=v.length
                if bvh.ray_cast(p,v/L,L-.02)[0] is None:h=True;break
            if h:vis[i]=True;md[i]=ds[i,j];break
    return a,vis,md
R=[(a,min(a+1500,n)) for a in range(0,n,1500)];vis=np.zeros(n,bool);md=np.full(n,9.,'f4')
with mp.get_context('fork').Pool(4) as P:
    for a,v,m in P.imap_unordered(run,R):vis[a:a+len(v)]=v;md[a:a+len(v)]=m
# close silhouettes: neighbours sharing two corners with visible faces of the same object
o=Z['o'];key=np.unique(np.c_[np.repeat(o,3),np.round(T.reshape(-1,3)*2e4)],axis=0,return_inverse=True)[1].ravel().reshape(-1,3);vv=np.zeros(key.max()+1,bool);vv[key[vis].ravel()]=True
kp=(vis|(vv[key].sum(1)>=3))&(ar>1e-11);np.savez('keep.npz',k=kp,d=md,v=vis);print('tris',n,'visible',vis.sum(),'kept',kp.sum(),round(time.time()-t0,1))
for i in range(10):print(i,(kp&(g==i)).sum(),end=' ')
