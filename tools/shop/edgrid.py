# where one can stand in the town: a bit per 16 cm, from the real shapes
import bpy,json,base64,numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from multiprocessing import Pool
from scipy import ndimage as ni
import ednet as E
Z=np.load('w/edt/m.npz');T=Z['T'].astype('f8');bv=BVHTree.FromPolygons(T.reshape(-1,3).tolist(),np.arange(len(T)*3).reshape(-1,3).tolist())
S=.16;X0,X1,Z0,Z1=-17.6,33.0,-32.0,34.4;NX=round((X1-X0)/S);NZ=round((Z1-Z0)/S)
def row(j):
    r=np.zeros(NX,np.uint8);z=Z0+(j+.5)*S
    for i in range(NX):
        x=X0+(i+.5)*S
        if E.depth(x,z)<.02:continue
        y=E.gy(x,z);h=bv.ray_cast(Vector((x,y+.42,z)),Vector((0,-1,0)),.85)
        if h[0] is None:r[i]=2;continue
        ok=True
        for k in(.50,.80,1.15,1.50):
            q=bv.find_nearest(Vector((x,y+k,z)),.10)
            if q[0] is not None:ok=False;break
        r[i]=1 if ok else 3
    return r
if __name__=='__main__':
    with Pool(3) as P:G=np.array(P.map(row,range(NZ),4))
    m=G==1;lab,n=ni.label(m);s=lab[int((30-Z0)/S),int((0-X0)/S)];w=lab==s;print('cells',m.sum(),'joined',w.sum(),'parts',n,'nofloor',(G==2).sum())
    for k,v in E.SHOPS.items():cx,cz,ry=v['front'];x,z=E._w(v,0,-1.5);print(k,'inside reached',w[int((z-Z0)/S),int((x-X0)/S)],[int(w[int((E._w(v,u,-d)[1]-Z0)/S),int((E._w(v,u,-d)[0]-X0)/S)]) for u in(-1,0,1) for d in(.8,1.8,2.4)])
    for nm,x,z in(('stadium',30.6,-17.8),('overlook',-10,-27),('cat',-14,-9),('wst',-13,-22),('sq',0,-1.5),('est',10.9,7)):print(nm,w[int((z-Z0)/S),int((x-X0)/S)])
    b=np.packbits(w.ravel().astype(np.uint8),bitorder='little').tobytes();import zlib;print('bytes',len(b),'z',len(zlib.compress(b,9)))
    r=w.ravel().astype(int);d=np.flatnonzero(np.diff(np.r_[0,r]));L=np.diff(np.r_[0,d,len(r)]);A='0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ-_';o=''
    for v in L:
        v=int(v)
        while v>=32:o+=A[32+(v&31)];v>>=5
        o+=A[v]
    print('text',len(o));np.save('w/edt/grid.npy',G);np.save('w/edt/walk.npy',w)
    json.dump(dict(s=S,x=X0,z=Z0,nx=NX,nz=NZ,r=o),open('edt_grid.json','w'))
