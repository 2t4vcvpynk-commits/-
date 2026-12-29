# after the export: the flood tower goes from the lane to behind the wall, and the three open gaps beside the lane get their brick
import gzip,json,struct,numpy as np,os,sys
D=os.path.dirname(os.path.abspath(__file__));SRC,OUT=sys.argv[1:3]
d=gzip.open(SRC).read();n=struct.unpack('<I',d[:4])[0];h=json.loads(d[4:4+n]);B=d[4+n:];sc=h['sc']
print({k:(v if not isinstance(v,(list,dict)) else len(v)) for k,v in h.items()});print(json.dumps(h['m'][0])[:300] if isinstance(h['m'],list) else list(h['m'].items())[:1])
if os.environ.get('LOOK'):sys.exit()
def CC(T,m):
    c=np.arange(m)
    while 1:
        o=c.copy();v=c[T].min(1)
        for k in range(3):np.minimum.at(c,T[:,k],v)
        c=c[c]
        if (c==o).all():break
    return np.unique(c,return_inverse=True)[1].ravel()
blob=bytearray();out=[]
def put(a):
    blob.extend(b'\0'*(-len(blob)%4));o=len(blob);blob.extend(a.tobytes());return[o,a.size]
def get(r,t):return np.frombuffer(B,t,r[1],r[0]).copy()
mv=cl=0
for e in h['m']:
    p=get(e['p'],'<i2').reshape(-1,4);q=get(e['q'],'i1').reshape(len(p),-1);l=get(e['l'],'<u2').reshape(len(p),-1);t=np.frombuffer(B,'u1',e['t'][1],e['t'][0]).copy().reshape(len(p),-1);u=get(e['u'],'<f4').reshape(len(p),-1);i=get(e['i'],'<u4' if e['w'] else '<u2')
    P=p[:,:3]/32767*sc
    # joined by place, not by index: hard edges split the vertices
    _,g=np.unique(p[:,:3],axis=0,return_inverse=True);g=g.ravel();T=g[i.reshape(-1,3)];m=g.max()+1;c=CC(T,m);c=c[g];k=c.max()+1
    lo=np.full((k,3),9e9);hi=-lo;np.minimum.at(lo,c,P);np.maximum.at(hi,c,P)
    near=lambda a,x0,x1,e=.06:(a[0]>x0-e)&(a[1]<x1+e)
    box=lambda x0,x1,y0,y1,z0,z1:(lo[:,0]>x0)&(hi[:,0]<x1)&(lo[:,1]>y0)&(hi[:,1]<y1)&(lo[:,2]>z0)&(hi[:,2]<z1)
    tw=box(-36.8,-34.3,-.05,17.3,34.8,37.2)&(hi[:,1]-lo[:,1]>.2)|box(-39.,-32.4,15.8,21,33,39.4)
    s=tw[c];mv+=s.sum();p[s,0]+=round(-3.3/sc*32767);p[s,2]+=round(-3.4/sc*32767)
    tr=i.reshape(-1,3);V=P[tr];tl,th=V.min(1),V.max(1)
    like=lambda x0,x1,y0,y1,z0,z1:((tl>np.array([x0,y0,z0])-.02)&(th<np.array([x1,y1,z1])+.02)).all(1)
    A=like(-37.6,-30.4,-.2,3.6,33.996,33.996)|like(-37.6,-30.4,3.6,3.72,33.6,34.2);N=like(-32.6,-21,-.2,3.2,40,40)|like(-32.6,-21,3.2,3.32,39.8,40.3)
    # what the light says at one place of a wall / of the white paint, for the pieces that were baked in the dark
    def lum(tri_,pt,ax):
        for t_ in tri_:
            a,b,c_=P[t_][:,ax];M_=np.array([b-a,c_-a]).T
            if abs(np.linalg.det(M_))<1e-9:continue
            w=np.linalg.solve(M_,np.array(pt)-a)
            if w.min()>-1e-3 and w.sum()<1.001:return (l[t_[0]]*(1-w.sum())+l[t_[1]]*w[0]+l[t_[2]]*w[1]).round().astype('<u2')
    WL={0:lum(tr[like(-37.6,-30.4,-.2,3.6,33.996,33.996)],(-37.2,3.3),[0,1]),2:lum(tr[like(-32.6,-21,-.2,3.2,40,40)],(-31.6,2.2),[0,1])}
    R_=np.hypot(P[:,0],P[:,2]);on=(abs(R_-6)<.09)&(abs(P[:,1]-.006)<.004);rg=on[tr].all(1)&(np.ptp(np.arctan2(P[tr][:,:,2],P[tr][:,:,0]),1)>.01)
    if rg.any() and e['m'] not in(10,):
        k_=tr[like(-.055,.055,.004,.008,-22,22)]
        if 1:
            v_=np.array([29348,34922],'<u2');r_=np.unique(tr[rg]);print('ring',rg.sum(),'normal y',np.median(q[r_,1]),v_);l[r_]=v_;q[r_,0]=0;q[r_,1]=127;q[r_,2]=0;CN_=np.cross(P[tr[rg]][:,1]-P[tr[rg]][:,0],P[tr[rg]][:,2]-P[tr[rg]][:,0])[:,1];print('wind',np.sign(CN_).mean());sw=np.nonzero(rg)[0][CN_<0];tr[sw]=tr[sw][:,::-1]
    # the worn patches had hard edges: the game paints them
    y3=(abs(P[tr][:,:,1]-.003)<.0022).all(1);dr=y3&((np.hypot(P[tr][:,:,0],P[tr][:,:,2])<2.4).all(1)|(np.hypot(abs(P[tr][:,:,0])-28.6,P[tr][:,:,2])<3.7).all(1))&(e['m']!=11)
    if dr.any():print('worn',e['m'],dr.sum(),P[tr[dr]][:,:,1].min(),P[tr[dr]][:,:,1].max())
    i=tr[~dr].ravel()
    X=[p,q,l,t,u];I=[i.astype('i8')];nv=len(p)
    for kw,S_,dv in((0,A,(-2.9,0,-.02)),(0,A,(.2,1.75,-.53)),(2,N,(-2.6,0,.02))):
        if not S_.any():continue
        ti=tr[S_];uq,r=np.unique(ti,return_inverse=True);cl+=len(ti);I.append(r.ravel()+nv);a=X[0][uq].copy()
        for z in range(3):a[:,z]+=round(dv[z]/sc*32767)
        X=[np.r_[X[0],a]]+[np.r_[v,v[uq]] for v in X[1:]];X[2][nv:]=np.where((np.ptp(P[uq][:,2])<.03)&(WL[kw] is not None),WL[kw] if WL[kw] is not None else 0,X[2][nv:]);nv+=len(uq)
    p,q,l,t,u=X;i=np.concatenate(I);big=len(p)>65535;E=dict(e);E['p']=put(p);E['q']=put(q);E['l']=put(l);E['t']=put(t);E['u']=put(u);E['i']=put(i.astype('<u4' if big else '<u2'))
    P=p[:,:3]/32767*sc;lo,hi=P.min(0),P.max(0);E['w']=bool(big);E['n']=len(p);E['tri']=len(i)//3;E['s']=[round(float(v),3) for v in(*((lo+hi)/2),np.linalg.norm(P-(lo+hi)/2,axis=1).max())]
    out.append(E)
h['m']=out;j=json.dumps(h,separators=(',',':')).encode();j+=b' '*(-len(j)%4);print('moved',mv,'copied',cl,len(d),len(j)+4+len(blob));gzip.GzipFile(OUT,'wb',9,mtime=0).write(struct.pack('<I',len(j))+j+blob)
