# everything about people -> people/ppl.bin.gz + textures
import sys,json,pickle,struct,gzip,os;sys.argv=[sys.argv[0]]+sys.argv[1:]
import heads as H;from heads import *;from scipy.spatial import cKDTree;from scipy import ndimage as nd;import bpy;from mathutils import Vector as Ve;from mathutils.bvhtree import BVHTree
sys.path.insert(0,'../shop');os.chdir('../shop');import packlib as pk;os.chdir('../ppl')
O='/home/user/-/public/onope/people/';os.makedirs(O,exist_ok=True);pk.O=O
what=sys.argv[1:] or['tex','geo']
def nz(v):return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def vnorm(P,T):
    n=np.zeros_like(P);f=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]])
    for k in range(3):np.add.at(n,T[:,k],f)
    return nz(n)
HV=.125   # the bottom eighth of a head picture: iris, mouth, teeth, plain skin, lashes
patch=lambda i,u,v,m=.12:np.stack([(i+m+(1-2*m)*u)/8,HV*(m+(1-2*m)*v)],-1)
SAVE=lambda *a,**k:(os.chdir('../shop'),pk.save(*a,**k),os.chdir('../ppl'))
if 'tex' in what:
    ir=np.asarray(Image.open('iris.png').convert('RGB').resize((128,128),Image.LANCZOS))/255.
    for n in H_:
        im=Image.open(f'hx_{n}.png');a=np.asarray(im.resize((1024,896),Image.LANCZOS)).astype(float)/255;A=np.ones((1024,1024,4));A[:896]=a;A[896:]=0;A[896:,:,3]=1
        sk=H_[n][2]['skin'];sk=np.array([(sk>>16)&255,(sk>>8)&255,sk&255])/255.;r=np.random.RandomState(3);nz_=nd.gaussian_filter(r.normal(0,1,(128,256)),2)*.10+nd.gaussian_filter(r.normal(0,1,(128,256)),12)*.35
        A[896:,0:128,:3]=ir;A[896:,128:256,:3]=(.20,.055,.05);A[896:,256:384,:3]=(.80,.76,.70);A[896:,384:640,:3]=sk*(1+nz_[...,None]*np.array([.5,1,1]));A[896:,640:768,:3]=(.045,.03,.027);A[896:,768:,:3]=(.62,.36,.33)
        SAVE('hd_'+n,A,'6x6',86,512)
    s=np.asarray(Image.open('strand.png')).astype(float)/255;W=np.concatenate([s,s],0);SAVE('hair',W,'6x6',86,512)
if 'tex' in what or 'fold' in what:
    for sx in'mf':
        SL=json.load(open(f'slots_{sx}.json'));A=np.zeros((2048,2048,3));A[...]=(.5,.5,1.)
        for n,s in SL.items():i=np.load(f'nm_{n if n[1]=="_" else sx+"_"+n}.npy');x,y=s%4,s//4;A[2048-(y+1)*512:2048-y*512,x*512:(x+1)*512]=i[::-1]
        SAVE('fold_'+sx,A,'6x6',90,1024)
    r=np.random.RandomState(5)   # a small weave for everybody
if 'geo' not in what:sys.exit()
blob=bytearray();J=dict(p={},h={},s={})
def put(a):
    while len(blob)%4:blob.append(0)
    o=len(blob);blob.extend(a.tobytes());return[o,int(a.size)]
QS=2.2
def mesh(P,N,T,W,uv=None,k=None,role=None,M=None):
    P=np.asarray(P);W=np.asarray(W).copy();o=np.argsort(-W,axis=1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1,keepdims=True)+1e-9;w=np.round(w*255);w[:,0]+=255-w.sum(1);assert np.isfinite(P).all()
    N=np.nan_to_num(N);
    e=dict(n=len(P),p=put(np.round(np.clip(P/QS,-1,1)*32767).astype('<i2')),q=put(np.round(np.clip(N,-1,1)*127).astype('i1')),i=put(np.asarray(T).astype('<u2').ravel()),b=put(o.astype('u1')),w=put(w.astype('u1')))
    assert len(P)<65536
    if uv is not None:e['u']=put(np.round(np.clip(uv,0,1)*65535).astype('<u2'))
    if k is not None:e['k']=put(np.round(np.clip(k,0,1)*255).astype('u1'))
    if role is not None:e['r']=put(np.asarray(role).astype('u1'))
    if M is not None:e['m']=put(np.round(np.clip(M/.05,-1,1)*32767).astype('<i2'))
    return e
# ---- clothes, shoes, skin parts: join the pieces of one item per level
import pickle
def join(l):
    c=0;P=[];N=[];T=[];W=[];U=[];K=[];R=[]
    for r in l:
        n=len(r['P']);P.append(r['P']);N.append(r['N']);T.append(np.asarray(r['T'])+c);W.append(r['W']);U.append(r['uv'] if r['uv'] is not None else np.tile([[.985,.985]],(n,1)));K.append(r['k']);R.append(r['role']);c+=n
    return[np.concatenate(x) for x in(P,N,T,W,U,K,R)]
for sx in'mf':
    D=pickle.load(open(f'p_{sx}.pkl','rb'));J['p'][sx]={}
    for n,l in D.items():
        e=[]
        for L in(0,1):
            q=[r for r in l if r['L'] in(L,2)]
            if not q:e.append(0);continue
            P,N,T,W,U,K,R=join(q)
            if n in('hand','arm','bare','legs','feet'):U=np.stack([(3.2+1.6*((P[:,0]*3+P[:,1])%1))/8,HV*(.15+.7*((P[:,2]*4+P[:,1]*2)%1))],1)
            e.append(mesh(P,N,T,W,U,K,R))
        J['p'][sx][n]=e
# ---- heads
bpy.ops.wm.read_factory_settings(use_empty=True)
def ball(E,r,n):
    P=[];U=[];T=[];K=[]
    for i in range(n+1):
        p=math.pi*i/n*.58
        for j in range(n*2):q=2*math.pi*j/(n*2);b=1+.055*math.exp(-(p/.44)**4);P.append(E+r*b*np.array([math.sin(p)*math.cos(q),math.sin(p)*math.sin(q),math.cos(p)]));U.append((.5+.46*math.sin(p)*math.cos(q),.5+.46*math.sin(p)*math.sin(q)));K.append(1-.62*float(np.clip((math.sin(p)*math.sin(q)-.06)/.42,0,1)))
    for i in range(n):
        for j in range(n*2):k=(j+1)%(n*2);T+=[(i*2*n+j,(i+1)*2*n+j,(i+1)*2*n+k),(i*2*n+j,(i+1)*2*n+k,i*2*n+k)]
    U=np.array(U);return np.array(P),np.array(T),patch(0,U[:,0],U[:,1],.0),np.array(K)
import math
lashf=[i for i,g in enumerate(G) if g in('helper-l-eyelashes-1','helper-r-eyelashes-1','helper-l-eyelashes-2','helper-r-eyelashes-2')]
D_=nz(np.random.RandomState(1).normal(0,1,(48,3)))
def skinw(P):   # head / neck / chest from heights: smooth, no candy wrapper
    y=P[:,1];W=np.zeros((len(P),19));h=sm(1.495,1.575,y-.35*np.clip(P[:,2]-.02,0,.1)*0+np.where(P[:,2]>.04,.035,0));c=sm(1.500,1.445,y);W[:,4]=h;W[:,2]=c*(1-h);W[:,3]=(1-h)*(1-c);return W
def decuv(P,T,uv,n):
    m=bpy.data.meshes.new('d');m.from_pydata([tuple(p) for p in P],[],[tuple(int(j) for j in t) for t in T]);l=m.uv_layers.new();l.data.foreach_set('uv',uv[np.asarray(T).ravel()].astype('f4').ravel());o=bpy.data.objects.new('d',m);bpy.context.scene.collection.objects.link(o);d=o.modifiers.new('d','DECIMATE');d.ratio=min(1,n/len(T));d.use_collapse_triangulate=True
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();V=np.array([v.co[:] for v in e.vertices]);u=np.zeros(len(e.loops)*2,'f4');e.uv_layers[0].data.foreach_get('uv',u);u=u.reshape(-1,2);mp={};Q=[];U=[];T2=[]
    for p in e.polygons:
        t=[]
        for li in p.loop_indices:
            vi=e.loops[li].vertex_index;k=(vi,round(float(u[li][0]),4),round(float(u[li][1]),4))
            if k not in mp:mp[k]=len(Q);Q.append(V[vi]);U.append(u[li])
            t.append(mp[k])
        T2+=[(t[0],t[a],t[a+1]) for a in range(1,len(t)-1)]
    bpy.data.objects.remove(o);return np.array(Q),np.array(T2),np.array(U)
uvfix=lambda q:np.stack([q[:,0],HV+(1-HV)*q[:,1]],1)
bag=[];Vn=shape({})
for i,g in enumerate(G):
    if g!='body':continue
    q=UV[FU[i]].mean(0)
    if q[1]<.15 and .74<q[0]<.94 and np.load('hx_m1.npz')['Y'][F[i]][:,1].mean()>1.5:bag.append(i)
for n in H_:
    d=np.load(f'hx_{n}.npz');Y=d['Y'];M=d['M'];vs=d['vs'];T=d['tri'];uv=uvfix(d['uv']);P=Y[vs]
    c=P[T].mean(1);kp=(c[:,1]>1.36)&(np.hypot(c[:,0],c[:,2]-.022)<np.interp(c[:,1],[1.36,1.43,1.46,1.50],[.100,.094,.105,.2]));T=T[kp]
    use=np.unique(T);ix=np.full(len(P),-1);ix[use]=np.arange(len(use));T=ix[T];P=P[use];uv=uv[use];Mm=M[:,vs[use]]
    # seams of the unwrap: faces that jump across the back of the head
    j=(np.ptp(uv[T][...,0],axis=1)>.5);P=list(P);uv=list(uv);src=list(range(len(use)));mp={}
    for t in np.nonzero(j)[0]:
        for a in range(3):
            v=T[t,a]
            if uv[v][0]<.5:
                if v not in mp:mp[v]=len(P);P.append(P[v]);uv.append(np.array([.9995,uv[v][1]]));src.append(v)
                T[t,a]=mp[v]
    P=np.array(P);uv=np.array(uv);src=np.array(src);Mm=Mm[:,src];N=vnorm(P,T)
    for a,b in mp.items():N[a]=N[b]=nz(N[a]+N[b])
    P=P-N*((.008+.022*sm(.070,.095,np.hypot(P[:,0],P[:,2]-.022)))*sm(1.462,1.430,P[:,1]))[:,None]   # what is under the clothes stays under them
    bv=BVHTree.FromPolygons([Ve(p) for p in P],[tuple(map(int,t)) for t in T]);K=np.array([np.mean([bv.ray_cast(Ve(p+q*.0006),Ve(x),.12)[0] is None for x in D_ if x@q>.08]) for p,q in zip(P,N)]);K=np.clip(.30+.78*K,0,1)**1.35
    parts=[(P,N,T,uv,K,Mm)]
    # mouth bag
    bs=sorted({q for i in bag for q in F[i]});bi={v:k for k,v in enumerate(bs)};bT=np.array([(bi[F[i][0]],bi[F[i][a]],bi[F[i][a+1]]) for i in bag for a in range(1,len(F[i])-1)]);bP=Y[bs];parts.append((bP,vnorm(bP,bT),bT,patch(1,np.full(len(bs),.5),np.full(len(bs),.5)),np.full(len(bs),.75),M[:,bs]))
    for g_,pp in(('helper-upper-teeth',2),('helper-lower-teeth',2)):
        ff=[F[i] for i,g in enumerate(G) if g==g_]
        if not ff:continue
        s_=sorted({q for f in ff for q in f});si={v:k for k,v in enumerate(s_)};tT=np.array([(si[f[0]],si[f[a]],si[f[a+1]]) for f in ff for a in range(1,len(f)-1)]);tP=Y[s_];parts.append((tP,vnorm(tP,tT),tT,patch(2,np.full(len(s_),.5),np.full(len(s_),.5)),np.full(len(s_),.8),M[:,s_]))
    E=d['E'];er=float(d['er']);lo=list(parts[:1])
    for s in(1,-1):
        eP,eT,eU,eK=ball(E*[s,1,1],er*.985,9);parts.append((eP,nz(eP-E*[s,1,1]),eT,eU,eK,np.zeros((len(MO),len(eP),3))))
    # lashes: fine dark hairs from the rim of the lid
    fem=H_[n][0];LP=[];LT=[];LM=[]
    for gi in lashf:
        up=G[gi].endswith('-2')
        q=np.array(F[gi]);
        if len(q)!=4:continue
        Pq=Y[q];z=np.abs(np.linalg.norm(Pq-E*np.array([np.sign(Pq[:,0].mean()),1,1]),axis=1));
        o=np.argsort(z);rt,tp=q[np.sort(o[:2])],q[np.sort(o[2:])]
        # pair every root with its nearer tip
        if np.linalg.norm(Y[rt[0]]-Y[tp[0]])>np.linalg.norm(Y[rt[0]]-Y[tp[1]]):tp=tp[::-1]
        for t in np.linspace(.12,.88,3 if fem else 2):
            a=Y[rt[0]]*(1-t)+Y[rt[1]]*t;b=Y[tp[0]]*(1-t)+Y[tp[1]]*t;L=(1.0 if fem else .7)*(1 if up else .45);b=a+(b-a)*L;w=nz(Y[rt[1]]-Y[rt[0]])*(.00042 if fem else .00034);ma=M[:,rt[0]]*(1-t)+M[:,rt[1]]*t;mb=M[:,tp[0]]*(1-t)+M[:,tp[1]]*t;i0=len(LP);LP+=[a-w,a+w,b];LM+=[ma,ma,mb];LT+=[(i0,i0+1,i0+2),(i0,i0+2,i0+1)]
    if LP:LP=np.array(LP);parts.append((LP,np.tile([[0,.3,.95]],(len(LP),1)),np.array(LT),patch(5,np.full(len(LP),.5),np.full(len(LP),.5)),np.full(len(LP),1.),np.stack(LM,1)))
    def cat(l):
        c=0;o=[[] for _ in range(6)]
        for p,nn,t,u_,k,m in l:o[0].append(p);o[1].append(nn);o[2].append(np.asarray(t)+c);o[3].append(u_);o[4].append(k);o[5].append(m if m is not None else np.zeros((len(MO),len(p),3)));c+=len(p)
        return[np.concatenate(x) for x in o[:5]]+[np.concatenate(o[5],1)]
    p,nn,t,u_,k,m=cat(parts);W=skinw(p);W[len(P):]=np.eye(19)[4];e0=mesh(p,nn,t,W,u_,k,None,m)
    Q,Tq,Uq=decuv(P+Mm[1]*.16+Mm[4]*.30,T,uv,1300);i=cKDTree(P).query(Q)[1];ll=[(Q,N[i],Tq,Uq,K[i],None)]
    for s in(1,-1):eP,eT,eU,eK=ball(E*[s,1,1],er*1.0,4);ll.append((eP,nz(eP-E*[s,1,1]),eT,eU,eK,None))
    p,nn,t,u_,k,_=cat(ll);W=skinw(p);e1=mesh(p,nn,t,W,u_,k);J['h'][n]=[e0,e1];print(n,len(parts),e0['n'],len(t),flush=True)
# ---- hair
HB=[]
for n in H_:
    d=np.load(f'hx_{n}.npz');q=d['Y'][d['vs']];q_=vnorm(q,d['tri']);k_=q[:,1]>1.53;HB.append((cKDTree(q[k_]),(q[k_],q_[k_])))
B=np.load('Xm.npy');Bf=np.load('Xf.npy');bb=[]
for X_ in(B,Bf):
    vv=sorted({j for i,g in enumerate(G) if g=='body' for j in F[i]});ii={v:k for k,v in enumerate(vv)};q=X_[vv];ff=[tuple(ii[j] for j in F[i]) for i,g in enumerate(G) if g=='body' and X_[F[i]].mean(0)[1]<1.50];bb.append(BVHTree.FromPolygons([Ve(p) for p in q],ff))
import glob
for f in sorted(glob.glob('hs_*.npz')):
    st=f[3:-4];d=np.load(f);P,N,U,K,T=(d[k] for k in'PNUKT');P=P.copy()
    if st in('long','bangs','pony','bun'):
        for i in np.nonzero(P[:,1]<1.53)[0]:
            for b in bb:
                l,nr,_,h=b.find_nearest(Ve(P[i]));s=(Ve(P[i])-l).dot(nr);w=.024+.010*((i//2)%5)/4
                if s<w:P[i]=np.array(P[i])+np.array(nr)*(w-s)*min(1,(1.53-P[i][1])/.05)
    # no head may stick out through the hair: rest on whichever is the largest here
    lk=np.arange(len(P))//2
    for (tr,pn) in HB:
        i=np.nonzero(P[:,1]>1.56)[0];d_,j_=tr.query(P[i],k=4);w_=1/(d_+2e-4)**2;w_/=w_.sum(1,keepdims=True);nn_=nz((pn[1][j_]*w_[...,None]).sum(1));sd=((P[i]-(pn[0][j_]*w_[...,None]).sum(1))*nn_).sum(1);need=.0028+.0045*((lk[i]*7)%5)/4*0+.0045*(.5+.5*np.sin(lk[i]*.61));near_=d_[:,0]<.05;P[i]+=nn_*(np.clip(need-sd,0,.03)*near_)[:,None]
    if st=='bald':   # stubs on the bare crown go
        br=np.r_[True,(T[1:].min(1)>T[:-1].max(1))];ids=np.cumsum(br)-1;T=T[[np.ptp(P[np.unique(T[ids==i])],axis=0).max()>.02 for i in ids]]
    W=np.zeros((len(P),19));h=sm(1.36,1.55,P[:,1]);W[:,4]=.25+.75*h;W[:,2]=.75-.75*h
    e0=mesh(P,N,T,W,U*[1,.5],K)
    # far version: every second lock, wider and with fewer joints
    q=[];st_=[];c={}
    # locks are runs of connected ribbon points
    tt=T.reshape(-1,3);br=np.r_[True,(tt[1:].min(1)>tt[:-1].max(1))];ids=np.cumsum(br)-1;LP=[];LN=[];LU=[];LK=[];LT=[];LW=[]
    for L_ in range(0,ids.max()+1,2):
        v=np.unique(tt[ids==L_]);v=v[:len(v)//2*2].reshape(-1,2);v=v[np.unique(np.r_[np.arange(0,len(v),2),len(v)-1])];m_=P[v].mean(1,keepdims=True);b=sum(map(len,LP));LP.append((m_+(P[v]-m_)*1.75).reshape(-1,3));LN.append(N[v].reshape(-1,3));LU.append(U[v].reshape(-1,2));LK.append(K[v].ravel());LW.append(W[v].reshape(-1,19))
        for i in range(len(v)-1):LT+=[(b+2*i,b+2*i+1,b+2*i+3),(b+2*i,b+2*i+3,b+2*i+2)]
    e1=mesh(np.concatenate(LP),np.concatenate(LN),np.array(LT),np.concatenate(LW),np.concatenate(LU)*[1,.5],np.concatenate(LK));J['s'][st]=[e0,e1];print(st,len(T),len(LT))
J['roles']=['top','pants','shirt','tie','dark','btn','card','shoe','sole','skin','trim','belt','metal','rib','white'];J['mo']=[m[0] for m in MO];J['fem']={n:H_[n][0] for n in H_};J['age']={n:H_[n][2].get('age',0) for n in H_};J['skin']={n:H_[n][2]['skin'] for n in H_}
h=json.dumps(J,separators=(',',':')).encode();h+=b' '*(-len(h)%4);d=struct.pack('<I',len(h))+h+bytes(blob);gzip.GzipFile(O+'ppl.bin.gz','wb',9,mtime=0).write(d);print('ppl',len(d)//1024,'KB gz',os.path.getsize(O+'ppl.bin.gz')//1024)
