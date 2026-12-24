# sky visibility and night light of the town on a coarse 3-D grid, from its real triangles (ray-traced)
import numpy as np,sys,multiprocessing as mp,time
from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh
P=np.fromfile('P.bin','f4').reshape(-1,3,3);K=np.fromfile('K.bin','u1');C=np.fromfile('C.bin','f4').reshape(-1,3)
AR0=sys.argv[1:6];TAG=AR0[0];X0,Z0=float(AR0[1]),float(AR0[2]);X1,Z1=X0+float(AR0[3]),Z0+float(AR0[4]);ST=.5;YS=np.array([.4,1.6,3.2,5.5,9,14,22,36],'f4');NX=int((X1-X0)/ST);NZ=int((Z1-Z0)/ST);NY=len(YS)
_c=P.mean(1);_k=(_c[:,0]>X0-60)&(_c[:,0]<X1+60)&(_c[:,2]>Z0-60)&(_c[:,2]<Z1+60);P,K,C=P[_k],K[_k],C[_k];N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);AR=np.linalg.norm(N,axis=1)/2;ok=AR>1e-7;P,K,C,N,AR=P[ok],K[ok],C[ok],N[ok]/(2*AR[ok][:,None]),AR[ok]
DU,DE=-420,-760
def scene():
    s=rs.EmbreeScene();TriangleMesh(s,P.astype('f4'));return s
def vpl():
    st=np.zeros(256);st[1]=34;st[2]=1.0;st[3]=.8;st[5]=2.4
    L=np.clip(C,0,1)**2.2*(st[K]*AR)[:,None];lu=L@[.3,.5,.2];m=lu>1e-5;c=P[m].mean(1);n=N[m];L=L[m]
    q=np.floor(c/np.array([1.2,1.2,1.2])).astype(int);d=np.abs(n).argmax(1)*2+(np.take_along_axis(n,np.abs(n).argmax(1)[:,None],1)[:,0]>0)
    key=np.c_[q,d];u,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();w=L@[.3,.5,.2];W=np.bincount(inv,w);S=np.stack([np.bincount(inv,L[:,i]) for i in range(3)],1)
    cc=np.stack([np.bincount(inv,c[:,i]*w)/W for i in range(3)],1);nn=np.stack([np.bincount(inv,n[:,i]*w)/W for i in range(3)],1);nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9
    lamp=np.bincount(inv,(K[m]==1)*w)/W>.5;k=S@[.3,.5,.2]>.012
    import json;E=[(np.array(p),np.array(c)*i*13) for p,c,i,_ in json.load(open('pl.json'))]+[(np.array(p,float),np.array(c)*k) for p,c,k in {'tw':[((-68.,6,39),(1,.93,.8),12),((70.,6,82),(1,.95,.86),9),((-13.,7.5,68),(.95,.97,1),13),((21.,6,83),(.95,.97,1),9),((-35.,7,44),(1,.93,.8),9),((-35.,6,57),(1,.93,.8),5),((-8.3,4.2,39),(.95,.97,1),8),((-3.6,3.2,35),(.95,.97,1),7),((-3.6,3.2,43),(.95,.97,1),7)]+[((14.,3.2,z),(1,.55,.3) if i%2 else (1,.74,.45),5.5) for i,z in enumerate(range(-42,62,8))]+[((x,y,86.9),(1,.95,.85),2.6) for x in(56,63,70,77) for y in(2.5,5.3,8.1)]+[((x,3.4,-41.5),(.95,.97,1),4) for x in(-3,4,10)],'tu':[((-22.,7,DU+0),(1,.93,.8),9),((-37.,4.5,DU),(1,.93,.8),3.5),((-37.3,2,DU-9.4),(1,.93,.8),1.2),((-50.1,4.1,DU+-4.5),(1,.9,.74),7.5),((-58,4.1,DU+4.4),(1,.9,.74),7.5),((-66.4,4.1,DU+-9.1),(1,.9,.74),7.5),((-66.4,4.1,DU+10.1),(1,.9,.74),7.5),((-77.6,4.1,DU+-8.5),(1,.9,.74),7.5),((-77.6,4.1,DU+8.5),(1,.9,.74),7.5),((-95.6,4.1,DU+-8.5),(1,.9,.74),7.5),((-95.6,4.1,DU+8.5),(1,.9,.74),7.5),((-73.1,4.1,DU+-24),(1,.9,.74),7.5),((-66.8,4.1,DU+-39),(1,.9,.74),7.5),((-66.8,4.1,DU+29),(1,.9,.74),7.5),((-73.1,4.1,DU+31),(1,.9,.74),7.5),((-66.9,4.1,DU+-17.6),(1,.9,.74),7.5),((-8.3,4.2,DU),(.95,.97,1),7)],'te':[((-17.,7,DE),(1,.9,.75),7),((-8.3,4.2,DE),(.95,.97,1),7)]}[TAG]]
    return np.r_[cc[k],[e[0] for e in E]],np.r_[nn[k],[[0,-1,0]]*len(E)],np.r_[S[k],[e[1] for e in E]],np.r_[lamp[k],[True]*len(E)]
def job(a):
    i0,i1=a;s=scene();rng=np.random.default_rng(i0);z=Z0+(np.arange(i0,i1)+.5)*ST;x=X0+(np.arange(NX)+.5)*ST
    Y,Zg,Xg=np.meshgrid(YS,z,x,indexing='ij');O=np.stack([Xg,Y,Zg],-1).reshape(-1,3).astype('f4');n=len(O)
    # inside a building?
    back=np.zeros(n)
    for d in np.eye(3):
        for g in(1,-1):
            D=np.tile((d*g).astype('f4'),(n,1));h=s.run(O,D);hit=h>=0;back+=hit&((N[np.maximum(h,0)]*D).sum(1)>.2)
    val=back<3
    R=64;gi=(np.arange(R)+.5)/R;ph=np.arange(R)*2.399963;c0=np.zeros(n);m1=np.zeros((n,3));of=rng.random(n)*6.283
    for r in range(R):
        y=gi[r];q=np.sqrt(1-y*y);D=np.stack([np.cos(ph[r]+of)*q,np.full(n,y),np.sin(ph[r]+of)*q],1).astype('f4');v=s.run(O,D,query='OCCLUDED');v=(np.asarray(v)<0).astype(float);c0+=v;m1+=v[:,None]*D
    c0/=2*R;m1/=2*R
    lc,ln,lI,lamp=vpl();S=np.zeros((n,3));Dv=np.zeros((n,3))
    for j in np.nonzero((lc[:,2]>z[0]-18)&(lc[:,2]<z[-1]+18))[0]:
        v=lc[j]-O;d2=(v*v).sum(1);w=val&(d2<324);dn=np.sqrt(d2);l=v/(dn[:,None]+1e-6);cs=-(l@ln[j]);cs=np.maximum(cs,.35 if lamp[j] else 0) if lamp[j] else np.maximum(cs,0);f=cs/(d2+.35)*np.clip(1-d2/324,0,1);w&=f*lI[j].max()>2e-4;ix=np.nonzero(w)[0]
        if not len(ix):continue
        o=O[ix];D=l[ix];src=(lc[j]+ln[j]*.03-o);dd=np.linalg.norm(src,axis=1);h=np.asarray(s.run(o,(src/dd[:,None]).astype('f4'),query='DISTANCE'));t=(h>=dd-.35)|(h<=0);ix=ix[t]
        S[ix]+=f[ix][:,None]*lI[j];Dv[ix]+=(f[ix]*(lI[j]@[.3,.5,.2]))[:,None]*l[ix]
    sh=(NY,i1-i0,NX);return i0,val.reshape(sh),c0.reshape(sh),m1.reshape(sh+(3,)),S.reshape(sh+(3,)),Dv.reshape(sh+(3,))
if __name__=='__main__':
    t=time.time();a=vpl();print('tris',len(P),'lights',len(a[0]),'lamps',a[3].sum());E=np.linspace(0,NZ,max(8,NZ//17)).astype(int)
    with mp.Pool(4) as p:R=p.map(job,list(zip(E[:-1],E[1:])),1)
    R.sort(key=lambda r:r[0]);np.savez('vol_'+TAG+'.npz',val=np.concatenate([r[1] for r in R],1),c0=np.concatenate([r[2] for r in R],1).astype('f4'),m1=np.concatenate([r[3] for r in R],1).astype('f4'),S=np.concatenate([r[4] for r in R],1).astype('f4'),D=np.concatenate([r[5] for r in R],1).astype('f4'));print('done',time.time()-t)
