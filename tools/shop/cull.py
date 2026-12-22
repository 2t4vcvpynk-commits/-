# m.npz -> keep.npy + dist: triangles somebody can see from where people can stand
import bpy,numpy as np,time,multiprocessing as mp
from mathutils.bvhtree import BVHTree
from mathutils import Vector
import json,os
SH=os.environ['SH'];WD=os.path.dirname(os.path.abspath(__file__))+'/w/'+SH+'/';t0=time.time();Z=np.load(WD+'m.npz');Mt=json.load(open(WD+'meta.json'));T=Z['T'].astype('f8');g=Z['g'];gl=Z['q'][:,4]>0;n=len(T)
st=(g<3)&~gl;bvh=BVHTree.FromPolygons(T[st].reshape(-1,3).tolist(),np.arange(st.sum()*3).reshape(-1,3).tolist())
x0,x1,z0,z1=Mt['stand']['rect'];ob=Mt['stand']['obst'];sp=max(.75,((x1-x0)*(z1-z0)/110)**.5);nx=max(2,round((x1-x0)/sp)+1);nz=max(2,round((z1-z0)/sp)+1)
xz=[(x+(0 if j%2 else sp*.25),z) for i,x in enumerate(np.linspace(x0,x1,nx)) for j,z in enumerate(np.linspace(z0,z1,nz))]
xz=[p for p in xz if x0<=p[0]<=x1 and not any(a<p[0]<b and c<p[1]<d for a,b,c,d in ob)]+[tuple(p) for p in Mt['stand']['extra']]
C=np.array([(x,y,z) for y in(1.05,1.62,1.85) for x,z in xz]);print('stand points',len(C))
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
kp=(vis|(vv[key].sum(1)>=3))&(ar>1e-11);np.savez(WD+'keep.npz',k=kp,d=md,v=vis);print('tris',n,'visible',vis.sum(),'kept',kp.sum(),round(time.time()-t0,1))
