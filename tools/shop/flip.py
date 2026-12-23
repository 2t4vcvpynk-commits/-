# sheets (objects of zero thickness, culled whole) whose back is open to the room: probably facing the wrong way
import bpy
import numpy as np,sys
from mathutils.bvhtree import BVHTree
from mathutils import Vector
sh=sys.argv[1];Z=np.load(f'w/{sh}/m.npz');k=np.load(f'w/{sh}/keep.npz')['k'];T=Z['T'].astype('f8');o=Z['o'];n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);a=np.linalg.norm(n,axis=1);n/=a[:,None]+1e-12;c=T.mean(1)
# the triangles that are kept, plus the culled one's own object: is there anything within 6 cm behind the back?
bv=BVHTree.FromPolygons(T.reshape(-1,3).tolist(),np.arange(len(T)*3).reshape(-1,3).tolist());out={}
for i in np.nonzero(~k&(a>.004))[0]:
    h=bv.ray_cast(Vector(c[i]-n[i]*1e-4),Vector(-n[i]),.25)
    if h[0] is None:out.setdefault(o[i],[0,c[i]]);out[o[i]][0]+=a[i]/2
tot={}
for x in out:
    m=o==x
    if not k[m].any():tot[x]=out[x]
for x,(q,p) in sorted(tot.items(),key=lambda e:-e[1][0])[:14]:print(sh,int(x),round(q,2),np.round(p,2).tolist(),n[o==x][0].round(2).tolist(),int((o==x).sum()))
