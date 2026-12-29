# holes in the ground and walls standing in the way
import bpy,numpy as np,json
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from ednet import *;pi_=math.pi
Z=np.load('w/edt/m.npz');T=Z['T'].astype('f8');st=~(Z['q'][:,4]>0);T=T[st];O=Z['o'][st];X=Z['x'][st];b=BVHTree.FromPolygons(T.reshape(-1,3).tolist(),np.arange(len(T)*3).reshape(-1,3).tolist());N=json.load(open('ednet.json'));H=[];B=[];n=0
for x in np.arange(-19,33,.21):
    for z in np.arange(-33,34,.21):
        d=depth(x,z)
        if d<.05 or any(a<x<c and e<z<f for a,c,e,f in N['obs']):continue
        n+=1;y=gy(x,z);h=b.ray_cast(Vector((x,y+.55,z)),Vector((0,-1,0)),3)
        if h[0] is None or abs(h[0][1]-y)>.13:H.append((round(x,1),round(z,1),round((h[0][1] if h[0] else -99)-y,2),int(X[h[2]]) if h[0] else -1))
        if d>.22:
            for k in range(8):
                a=k*pi_/4;h=b.ray_cast(Vector((x,y+1.3,z)),Vector((math.sin(a),0,math.cos(a))),.13)
                if h[0]:B.append((round(x,1),round(z,1),int(X[h[2]])));break
print(n,'holes',len(H),'blocked',len(B))
def clus(L):
    C=[]
    for p in L:
        for c in C:
            if math.hypot(c[0][0]-p[0],c[0][1]-p[1])<1.3:c.append(p);break
        else:C.append([p])
    return[(c[0],len(c)) for c in C]
print('H',clus(H));print('B',clus(B))
import sys
for ax in sys.argv[1:]:
    x,z=map(float,ax.split(','));c=T.mean(1);m=(np.abs(c[:,0]-x)<1.2)&(np.abs(c[:,2]-z)<1.2)&(np.abs(c[:,1]-gy(x,z)-1.3)<1.2);
    for o in np.unique(O[m]):
        t=T[O==o].reshape(-1,3);print(o,int(X[O==o][0]),t.min(0).round(2),t.max(0).round(2),len(t)//3)
