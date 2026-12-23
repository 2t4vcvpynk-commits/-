# parts.py <m|f> : simulated garments + hand-made details -> p_<sex>.pkl (rig space: P,N,W,role,k,uv,tri for LOD0/1), bakes the fold atlas slots
import sys,pickle,os,math,xatlas;from cloth2 import *;from scipy.spatial import cKDTree;from scipy import ndimage as nd
SX=sys.argv[1];X=np.load(f'X{SX}.npy');fem=SX=='f';S_=512
ROLE=['top','pants','shirt','tie','dark','btn','card','shoe','sole','skin','trim','belt','metal','rib','white']
def nz(v):return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def fan(Fs):return np.array([(f[0],f[a],f[a+1]) for f in Fs for a in range(1,len(f)-1)])
# ---- turn the hands so that the palms match the rig, spread over the forearm
u=A_.u
def twist(X):
    X=X.copy()
    for s in(1,-1):
        w=WT[:,[BN['el'+('L' if s>0 else 'R')],BN['ha'+('L' if s>0 else 'R')],BN['fi'+('L' if s>0 else 'R')]]].sum(1);a0=np.array([s*A_.a[0],A_.a[1],0]);ax=np.array([s*u[0],u[1],0]);v=(X-a0)@ax;q=.76*sst(.33,.53,v)*(w>.5)
        d=X-a0-np.outer(v,ax);e1=nz(np.cross(ax,[0,0,1]));e2=np.cross(ax,e1);A,B=d@e1,d@e2;q=q*(-s)*-1*SGN;c,t=np.cos(q),np.sin(q);D=np.outer(A*c-B*t,e1)+np.outer(A*t+B*c,e2);m=w>.5;X[m]=(a0+np.outer(v,ax)+D)[m]
    return X
SGN=1
def palm(X):   # normal of the left palm
    k=lambda n:joint(X,n);a=k('l-finger-2-1')-k('l-finger-5-1');b=k('l-finger-3-1')-k('l-hand');n=nz(np.cross(a,b));t=k('l-finger-3-4')-k('l-finger-3-1');return n*np.sign(n@(t-b*(t@b)/(b@b)))
want=nz(np.array([-.72,0,-.70]))
c=[]
for SGN in(1,-1):c.append(palm(twist(X))@want)
SGN=1 if c[0]>c[1] else -1;X=twist(X);print('palm',palm(X).round(2),max(c))
def relaxhand(X):   # fingers together and slightly curled, thumb laid against them
    X=X.copy()
    for s,sd in((1,'l'),(-1,'r')):
        J={k:[joint(X,f'{sd}-finger-{k}-{i}') for i in(1,2,3,4)] for k in range(1,6)};wr=joint(X,f'{sd}-hand');ax=nz(J[3][0]-wr);n=nz(np.cross(J[2][0]-J[5][0],ax));t=J[3][3]-J[3][0]
        if n@(t-ax*(t@ax))<0:n=-n     # out of the palm
        lat=nz(np.cross(n,ax));near=np.linalg.norm(X-J[3][0],axis=1)<.16;id_=np.nonzero(near)[0];P=X[id_]
        # which finger a point belongs to
        def seg(p,a,b):d=b-a;t=np.clip(((p-a)@d)/(d@d),0,1);return np.linalg.norm(p-a-np.outer(t,d),axis=1)
        D=np.stack([np.min([seg(P,J[k][i],J[k][i+1]) for i in range(3)],0) for k in range(1,6)],1);own=D.argmin(1)+1
        def rot(p,o,a,q):
            q=q[:,None];v=p-o;return o+v*np.cos(q)+np.cross(np.broadcast_to(a,v.shape),v)*np.sin(q)+a*(v@a)[:,None]*(1-np.cos(q))
        for k in range(1,6):
            m=own==k
            if not m.any():continue
            jj=[j.copy() for j in J[k]];p=P[m];d=nz(jj[3]-jj[0])
            if k>1:
                side=np.arctan2(d@lat,d@ax);want=np.radians((k-3)*-2.2)*(1 if (J[2][0]-J[3][0])@lat>0 else -1);seq=[(0,n,-(side-want)*np.sign(np.cross(ax,lat)@n)*-1 if 0 else 0)]
                # turn about the palm's normal
                for sg in(1,-1):
                    e=rot(d[None],np.zeros(3),n,np.array([sg*(side-want)]))[0]
                    if abs(np.arctan2(e@lat,e@ax)-want)<1e-3 or abs(np.arctan2(e@lat,e@ax)-want)<abs(side-want)*.5:A=[(0,n,sg*(side-want))];break
                cur=[np.radians(c) for c in((14,20,14) if k<4 else (20,24,16))];c_ax=lat if (np.cross(lat,ax)@n)>0 else -lat;A+=[(i,c_ax,cur[i]) for i in range(3)]
            else:
                toward=nz(J[2][1]-J[1][1]);a1=nz(np.cross(d,toward));A=[(0,a1,np.radians(13)),(1,a1,np.radians(9)),(2,a1,np.radians(8))]
            for i,a,q in A:
                o=jj[i];u_=nz(jj[min(i+1,3)]-o);w=sst(-.010,.010,(p-o)@u_)
                if i==0:w=sst(-.016,.012,(p-o)@u_)
                p=rot(p,o,a,q*w)
                for h in range(i+1,4):jj[h]=rot(jj[h][None],o,a,np.array([q]))[0]
            P[m]=p
        X[id_]=P
    return X
X=relaxhand(X)
P_,Fb_,W_b,vs=bodym(X);TB=fan(Fb_);NB=nz(sum([np.zeros_like(P_)]))if 0 else None
def vnorm(P,T):
    n=np.zeros_like(P);f=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]])
    for k in range(3):np.add.at(n,T[:,k],f)
    return nz(n)
NB=vnorm(P_,TB);ARMB=W_b[:,5:13].sum(1);BB=BVHTree.FromPolygons([Ve(p) for p in P_],Fb_)
TA=cKDTree(P_[ARMB>.12]);IA=np.nonzero(ARMB>.12)[0];TT=cKDTree(P_[ARMB<.9]);IT=np.nonzero(ARMB<.9)[0]
def wskin(P,arm=None,skirt=False):
    """bone weights from the body underneath"""
    W=np.zeros((len(P),19));arm=np.zeros(len(P)) if arm is None else arm
    for t,I,m in((TA,IA,arm>=.5),(TT,IT,arm<.5)):
        if not m.any():continue
        d,i=t.query(P[m],k=8);w=1/(d+.008)**2;w/=w.sum(1,keepdims=True);W[m]=(W_b[I[i]]*w[...,None]).sum(1)
    if skirt:
        y=P[:,1];h=sst(.72,.95,y);L=sst(-.10,.10,P[:,0]);W[:]=0;W[:,0]=h;kn=(1-sst(.38,.55,y))*.55
        for s,sd in((L,'L'),(1-L,'R')):W[:,BN['th'+sd]]=(1-h)*s*(1-kn);W[:,BN['kn'+sd]]=(1-h)*s*kn
    return W
OUT={}
_f=(np.abs(P_[:,0])>.055)&(np.abs(P_[:,0])<.135)&(P_[:,1]>1.14)&(P_[:,1]<1.33)&(P_[:,2]>0)&(ARMB<.2);_q=P_[_f&(P_[:,0]>0)];_t=_q[_q[:,2].argmax()];SPOT=[_t+[0,0,.012],_t*[-1,1,1]+[0,0,.012]];print('spot',_t.round(3))
GL={}
def use(n):
    global GB;d=gl(n);GB=BVHTree.FromPolygons([Ve(p) for p in d['P']],[tuple(map(int,t)) for t in d['F']]);return n
def plug(P,T,arm,bd):   # close the pin holes left at the poles of the body's mesh
    T=[tuple(map(int,t)) for t in T];P=list(P);arm=list(arm);bd=np.array(bd).copy()
    for l in loops(np.array(P),T,0):
        if len(l)>=14:continue
        c=len(P);q=[P[i] for i in l];P.append(np.mean(q,0));arm.append(arm[l[0]]);e={(a,b) for t in T for a,b in((t[0],t[1]),(t[1],t[2]),(t[2],t[0]))}
        for a,b in zip(l,np.roll(l,-1)):
            a,b=int(a),int(b);T.append((b,a,c) if (a,b) in e else (a,b,c))
    return np.array(P),np.array(T),np.array(arm),bd
def gl(n):
    if n not in GL:
        d=np.load(f'g_{SX}_{n}.npz');u_=np.unique(d['F']);ix=np.zeros(len(d['P']),int);ix[u_]=np.arange(len(u_));P,T,arm,bd=plug(d['P'][u_],ix[d['F']],d['arm'][u_],d['bd'][u_]);P=calm(P,T,bd,*((.0016,.0032) if fem else (.0024,.0045)),SPOT);GL[n]=dict(P=P,F=T,arm=arm)
    return GL[n]
def rec(P,T,W,N=None,k=None,uv=None,role=0,L=2):
    """one mesh; uv None = plain; L: 0 near only, 1 far only, 2 both"""
    T=np.asarray(T);N=vnorm(P,T) if N is None else N;return dict(P=np.asarray(P),T=T,N=N,W=W,k=np.ones(len(P)) if k is None else np.asarray(k),uv=uv,role=np.full(len(P),ROLE.index(role)) if isinstance(role,str) else role,L=L)
SLOT={}
def slot(n):
    if n not in SLOT:SLOT[n]=len(SLOT)
    return SLOT[n]
def decim(P,T,n):
    m=bpy.data.meshes.new('d');m.from_pydata([tuple(p) for p in P],[],[tuple(int(j) for j in t) for t in T]);o=bpy.data.objects.new('d',m);bpy.context.scene.collection.objects.link(o);d=o.modifiers.new('d','DECIMATE');d.ratio=min(1,n/len(T));d.use_collapse_triangulate=True
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();Q=np.array([v.co[:] for v in e.vertices]);F_=[tuple(p.vertices) for p in e.polygons];bpy.data.objects.remove(o);return Q,fan(F_)
def garment(n,t0=3200,t1=650,role='top',edit=None,wfix=None):
    f=f'g_{SX}_{n}.npz'
    if not os.path.exists(f):print('missing',f);return None
    d=gl(n);P,T,arm=d['P'],d['F'],d['arm']
    if edit:T=edit(P,T)
    N=vnorm(P,T);bv=BVHTree.FromPolygons([Ve(p) for p in P],[tuple(int(j) for j in t) for t in T])
    # light that reaches each point of the cloth
    r=np.random.RandomState(1);D=nz(r.normal(0,1,(40,3)));ao=np.zeros(len(P))
    for i in range(len(P)):
        dd=D[(D@N[i])>.05];h=0
        o=Ve(P[i]+N[i]*.002)
        for q in dd:
            if bv.ray_cast(o,Ve(q),.10)[0] is None and BB.ray_cast(o,Ve(q),.10)[0] is None:h+=1
        ao[i]=h/max(1,len(dd))
    # even out single dark points, and keep the chest plain cloth
    nb_=cKDTree(P).query(P,k=9)[1];sm_=np.median(ao[nb_],1);ao=np.where(ao<sm_-.10,sm_,ao);ws=np.zeros(len(P))
    for q in SPOT:ws=np.maximum(ws,np.exp(-(np.linalg.norm(P-q,axis=1)/.045)**4))
    j_=np.nonzero(ws>.02)[0]
    if len(j_):
        nn_=cKDTree(P).query_ball_point(P[j_],.035);Ns=nz(np.array([N[i].mean(0) for i in nn_]));N=N.copy();N[j_]=nz(N[j_]*(1-ws[j_,None])+Ns*ws[j_,None]);ao=ao*(1-ws)+.86*ws
    ao=.25+.75*np.clip(ao*1.12,0,1)
    Q0,T0=decim(P,T,t0);Q1,T1=decim(P,T,t1)
    def edge_(T):
        T=np.asarray(T);e=np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1);u,c=np.unique(e,axis=0,return_counts=True);return np.unique(u[c==1])
    b0,b1=edge_(T),edge_(T1)   # keep the open ends (cuffs, hems) straight from afar
    if len(b0) and len(b1):
        d_,i_=cKDTree(P[b0]).query(Q1[b1]);ok=d_<.05;Q1[b1[ok]]=P[b0][i_[ok]]
    hz=cKDTree(P);res=[]
    # unwrap the near one, bake the difference to the real folds
    A=xatlas.Atlas();A.add_mesh(Q0.astype('f4'),T0.astype('u4'));co=xatlas.ChartOptions();co.normal_deviation_weight=1.2;co.max_cost=5;po=xatlas.PackOptions();po.resolution=S_;po.padding=3;po.bilinear=True;po.rotate_charts=True
    ar=np.linalg.norm(np.cross(Q0[T0[:,1]]-Q0[T0[:,0]],Q0[T0[:,2]]-Q0[T0[:,0]]),axis=1).sum()/2;tp=math.sqrt(S_**2*.72/ar)
    for _ in range(20):
        A=xatlas.Atlas();A.add_mesh(Q0.astype('f4'),T0.astype('u4'));po.texels_per_unit=tp;A.generate(co,po)
        if A.atlas_count<=1 and max(A.width,A.height)<=S_:break
        tp*=.96
    vm,ix,uv=A[0];uv=uv*np.array([A.width,A.height])/S_;Q=Q0[vm];N0=vnorm(Q0,T0)[vm];tr=ix.astype(int)
    img=np.zeros((S_,S_,3));img[...]=(.5,.5,.8);hit=np.zeros((S_,S_),bool);p=uv*S_
    TB_=T;
    for a,b,c in tr:
        A2,B2,C2=p[a],p[b],p[c];x0,x1=int(max(min(A2[0],B2[0],C2[0])-1,0)),int(min(max(A2[0],B2[0],C2[0])+2,S_));y0,y1=int(max(min(A2[1],B2[1],C2[1])-1,0)),int(min(max(A2[1],B2[1],C2[1])+2,S_));d_=(B2[0]-A2[0])*(C2[1]-A2[1])-(C2[0]-A2[0])*(B2[1]-A2[1])
        if abs(d_)<1e-9 or x1<=x0 or y1<=y0:continue
        x,y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5);w1=((x-A2[0])*(C2[1]-A2[1])-(C2[0]-A2[0])*(y-A2[1]))/d_;w2=((B2[0]-A2[0])*(y-A2[1])-(x-A2[0])*(B2[1]-A2[1]))/d_;w0=1-w1-w2;k=(w0>-.01)&(w1>-.01)&(w2>-.01)
        if not k.any():continue
        w=np.stack([w0[k],w1[k],w2[k]],1);pt=w@Q[[a,b,c]];n0=nz(w@N0[[a,b,c]]);e1,e2=Q[b]-Q[a],Q[c]-Q[a];du,dv=uv[b]-uv[a],uv[c]-uv[a];dt=du[0]*dv[1]-dv[0]*du[1]
        if abs(dt)<1e-14:continue
        S=nz((e1*dv[1]-e2*du[1])/dt);T_=nz((e2*du[0]-e1*dv[0])/dt)
        dd,ii=hz.query(pt,k=5);ww=1/(dd+.0015)**2;ww=ww*((N[ii]*n0[:,None]).sum(-1)>-.2);ww/=ww.sum(1,keepdims=True)+1e-9;nh=nz((N[ii]*ww[...,None]).sum(1)+n0*1e-4);aa=(ao[ii]*ww).sum(1)
        M=np.stack([np.broadcast_to(S,n0.shape),np.broadcast_to(T_,n0.shape),n0],2)
        try:l=np.linalg.solve(M,nh[...,None])[...,0]
        except np.linalg.LinAlgError:continue
        l=nz(l);l[:,2]=np.maximum(l[:,2],.12);l=nz(l);img[y0:y1,x0:x1][k]=np.stack([l[:,0]*.5+.5,l[:,1]*.5+.5,aa],1);hit[y0:y1,x0:x1]|=k
    ii=nd.distance_transform_edt(~hit,return_distances=False,return_indices=True);img=img[tuple(ii)]
    s=slot(f'{SX}_{n}');np.save(f'nm_{SX}_{n}.npy',img.astype('f4'));sx,sy=s%4,s//4;U=lambda q:(q*.996+.002+np.array([sx,sy]))/4.
    ta=cKDTree(P);am=lambda q:arm[ta.query(q)[1]];sk=n=='skirt'
    W0=wskin(Q,am(Q),sk);W1=wskin(Q1,am(Q1),sk)
    d1,i1=cKDTree(Q).query(Q1);
    a0=rec(Q,tr,W0,N0,uv=U(uv),role=role,L=0);N1=nz((N[hz.query(Q1,k=6)[1]]).sum(1));a1=rec(Q1,T1,W1,N1,k=.42+.58*ao[hz.query(Q1)[1]],role=role,L=1);a0['bv']=bv;a0['hi']=(P,T,arm,N);a0['slot']=s;print(n,len(tr),len(T1),'tex/m',round(tp),flush=True);return[a0,a1]
bpy.ops.wm.read_factory_settings(use_empty=True)
# ---- things laid on the front (or back) of a garment
def ray(bv,x,y,back=0):
    h=bv.ray_cast(Ve((x,y,-.6 if back else .6)),Ve((0,0,1 if back else -1)),.8);return None if h[0] is None else(h[0].z)
def patch(bv,y1,y0,xl,xr,off,role,n=10,m=4,k=1.,edge=.72,back=0,bulge=0,L=2,cap=1):
    P=[];K=[];fl=-1 if back else 1;last=None
    for i in range(n+1):
        t=i/n;y=y1+(y0-y1)*t;l=xl(t) if callable(xl) else xl;r=xr(t) if callable(xr) else xr
        for j in range(m+1):
            x=l+(r-l)*j/m;z=ray(bv,x,y,back)
            if z is None:z=last if last is not None else .1*fl
            last=z;e=j in(0,m) or(cap and i in(0,n));P.append((x,y,z+fl*((off(t) if callable(off) else off)*(1 if not e else .25)+bulge*math.sin(math.pi*j/m))));K.append(k*(edge if e else 1))
    P=np.array(P);w=m+1;T=[]
    for i in range(n):
        for j in range(m):a=i*w+j;T+=[(a,a+w,a+w+1),(a,a+w+1,a+1)] if not back else [(a,a+w+1,a+w),(a,a+1,a+w+1)]
    Q=P.reshape(n+1,w,3)
    # smooth the depth a little so that small folds below do not show through
    z=Q[...,2];z[:]=np.maximum(z,nd.gaussian_filter(z,1.,mode='nearest')) if not back else np.minimum(z,nd.gaussian_filter(z,1.,mode='nearest'));P=Q.reshape(-1,3)
    return rec(P,T,wskin(P),k=K,role=role,L=L)
def disc(bv,x,y,r,off,role,k=1.,L=0,n=8):
    z=ray(bv,x,y)
    if z is None:return None
    z+=off;P=[(x,y,z+.0012)]+[(x+math.cos(a)*r,y+math.sin(a)*r,z) for a in np.linspace(0,2*math.pi,n,endpoint=False)]+[(x+math.cos(a)*r*1.05,y+math.sin(a)*r*1.05,z-.004) for a in np.linspace(0,2*math.pi,n,endpoint=False)];T=[(0,1+i,1+(i+1)%n) for i in range(n)]+[t for i in range(n) for t in((1+i,1+n+i,1+n+(i+1)%n),(1+i,1+n+(i+1)%n,1+(i+1)%n))];P=np.array(P);return rec(P,T,wskin(P),k=[k]*(n+1)+[k*.6]*n,role=role,L=L)
def loft(rows,role,W=None,k=None,closed=False,L=2):
    """rows: m rings of n points"""
    R=np.array(rows);m,n=R.shape[:2];P=R.reshape(-1,3);T=[]
    for i in range(m-1):
        for j in range(n if closed else n-1):a,b=i*n+j,i*n+(j+1)%n;T+=[(a,a+n,b+n),(a,b+n,b)]
    return rec(P,T,wskin(P) if W is None else W(P),k=None if k is None else np.repeat(np.asarray(k),n) if np.ndim(k)==1 else np.asarray(k).ravel(),role=role,L=L)
def neckr(y,th):   # radius of the neck seen from its axis
    d=Ve((math.sin(th),0,math.cos(th)));h=BB.ray_cast(Ve((0,y,ZN))+d*.3,-d,.3);return .05 if h[0] is None else max(.04,.3-h[3])
def ringw(y,bv,off,th):   # waist: point on a garment around the trunk's axis
    d=Ve((math.sin(th),0,math.cos(th)));h=bv.ray_cast(Ve((0,y,0))+d*.45,-d,.45);r=.12 if h[0] is None else .45-h[3];return np.array([d.x*(r+off),y,d.z*(r+off)])
def around(bv,ys,offs,role,ks=None,n=36,L=2):
    ths=np.linspace(0,2*np.pi,n,endpoint=False);rows=[]
    for y,o in zip(ys,offs):
        q=np.array([ringw(y,bv,o,t) for t in ths]);r=np.hypot(q[:,0],q[:,2]);r=np.maximum(r,nd.gaussian_filter1d(r,1.2,mode='wrap'));rows.append(np.stack([np.sin(ths)*r,q[:,1],np.cos(ths)*r],1))
    return loft(rows,role,k=ks,closed=True,L=L)
def loops(P,T,least=14):   # the open edges, each as a ring ordered round its own axis
    T=np.asarray(T);e=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]);k,c=np.unique(np.sort(e,1),axis=0,return_counts=True);b=k[c==1];p={int(v):int(v) for v in np.unique(b)}
    def f(a):
        while p[a]!=a:p[a]=p[p[a]];a=p[a]
        return a
    for x,y in b:p[f(int(x))]=f(int(y))
    g={}
    for v in p:g.setdefault(f(v),[]).append(v)
    L=[]
    for l in g.values():
        if len(l)<max(3,least):continue
        l=np.array(l);q=P[l]-P[l].mean(0);u_,_,vt=np.linalg.svd(q,full_matrices=False);a=np.arctan2(q@vt[1],q@vt[0]);L.append(l[np.argsort(a)])
    return L
def rib(g,which,h,off,role='rib',k=1.,n=None,rows=3,full=None,cut=None):
    """a knitted band along an open edge: which = neck, hem, cuffs"""
    P,T,arm,N=g['hi'];o=[]
    if full:d_=gl(full);P,T,arm=d_['P'],d_['F'],d_['arm']
    for l in loops(P,T):
        c=P[l].mean(0);w='neck' if c[1]>1.36 and abs(c[0])<.05 else 'cuffs' if abs(c[0])>.15 and arm[l].mean()>.5 else 'hem'
        if w!=which:continue
        nn=n or(30 if w=='neck' else 40 if w=='hem' else 16);q=P[l];d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[q,q[:1]],axis=0),axis=1))];s=np.linspace(0,d[-1],nn,endpoint=False);q=np.stack([np.interp(s,d,np.r_[q[:,i],q[:1,i]]) for i in range(3)],1)
        for _ in range(3):q=q*.5+(np.roll(q,1,0)+np.roll(q,-1,0))*.25
        ax=nz(c-P[np.linalg.norm(P-c,axis=1)<.25].mean(0)) if w!='cuffs' else np.array([np.sign(c[0])*u[0],u[1],0]);ax=np.array([0,-1.,0]) if w=='hem' else ax
        if w=='neck':ax=np.zeros(3)
        R=[];bv=g['bv']
        for i in range(rows):
            t=i/(rows-1);e=[]
            for p in q:
                if w=='neck':out_=nz((p-c)*[1,0,1]);p2=p+out_*(h*t-.004)+np.array([0,.004*(1-t),0]);ll,nr,_,_=bv.find_nearest(Ve(p2));e.append(np.array(ll)+np.array(nr)*(off*(1 if 0<t<1 else .15 if t==1 else .6))+(np.array([0,.002,0]) if t==0 else 0))
                else:
                    p2=p-ax*h*t;rad=p2-c-ax*((p2-c)@ax);ll,nr,_,_=bv.find_nearest(Ve(p2));e.append(np.array(ll)+nz(rad)*(off*(1 if t<1 else .1)))
            R.append(e)
        a_=(lambda Pq:wskin(Pq,np.full(len(Pq),1. if w=='cuffs' else 0.)));r=loft(R,role,W=a_,k=[k*.92]+[k]*(rows-2)+[k*.75],closed=True);
        cc=r['P'].mean(0);out_=((r['P']-cc)*r['N']);
        if w!='neck' and ((r['P']-cc-np.outer((r['P']-cc)@ax,ax))*r['N']).sum()<0 or w=='neck' and r['N'][:,1].sum()<0:r['T']=r['T'][:,::-1];r['N']=-r['N']
        if cut:
            c_=r['P'][r['T']].mean(1);r['T']=r['T'][~((c_[:,2]>0)&(np.abs(c_[:,0])<cut(c_[:,1])))]
        o.append(r)
    return o
def nk(n):   # radius and height of the neck opening by angle
    d=gl(n);P,T=d['P'],np.asarray(d['F'])
    for l in loops(P,T):
        q=P[l];c=q.mean(0)
        if c[1]>1.36 and abs(c[0])<.05 and len(l)>20:
            t=np.arctan2(q[:,0],q[:,2]-ZN)%(2*np.pi);r=np.hypot(q[:,0],q[:,2]-ZN);b=np.linspace(0,2*np.pi,73);o=np.argsort(t);R=np.interp(b,t[o],r[o],period=2*np.pi);Y=np.interp(b,t[o],q[o,1],period=2*np.pi)
            R,Y=[np.r_[(v:=nd.gaussian_filter1d(a[:-1],2.2,mode='wrap')),v[:1]] for a in(R,Y)];return(lambda t:float(np.interp(t%(2*np.pi),b,R))),(lambda t:float(np.interp(t%(2*np.pi),b,Y)))
    return(lambda t:neckr(1.475,t)+.012),(lambda t:1.45+.02*math.sin(t/2)**2)
def collar(role='shirt',open_=.24,dr=.004,h=.034,fall=.044,pt=.022,L=2,k=1.,g=None,short=0,openall=0):
    if g:
        Rn,Yn=nk(g);n=40;ths=np.linspace(open_,2*np.pi-open_,n);R=[]
        # out of the neck edge, up round the neck, over and down on the shoulders
        for up,inn,o in ((-.10,0.,.001),(.45,.45,.001),(.92,.85,.002),(1.04,.88,.007),(.98,.80,.013),(.55,.45,.019),(.05,.05,.021),(-.32,-.18,.021)) if not short else ((-.10,0.,.0),(.45,.45,.0),(.92,.85,.001),(1.10,.88,.004),(1.06,.82,.009),(.75,.60,.0115),(.30,.40,.012),(.02,.24,.012)):
            e=[];op=.006 if o<.01 and not openall else open_
            for t in np.linspace(op,2*np.pi-op,n):
                fr=max(0,math.cos(t))**3;rn=Rn(t);r1=min(rn,neckr(1.485,t)+dr);r=rn+(r1-rn)*inn+o;y=Yn(t)+.002+(h+.006*math.sin(t/2)**2)*up;x,z=math.sin(t)*r,ZN+math.cos(t)*r
                if up<.5 and o>.015:   # the leaf lies on the garment
                    y-=pt*fr*(.55-up);x+=math.copysign(.010,x)*fr*(.55-up);y0=GB.ray_cast(Ve((x,1.7,z)),Ve((0,-1,0)),.6)[0]
                    if y0 is not None and y0.y<1.52:y=max(y,y0.y+.0045) if fr<.3 else y
                    ll,nr,_,_=GB.find_nearest(Ve((x,y,z)));sd=(Ve((x,y,z))-ll).dot(nr)
                    if sd<.006:x,y,z=np.array((x,y,z))+np.array(nr)*(.006-sd)
                e.append((x,y,z))
            R.append(e)
        r=loft(R,role,W=wneck,k=[.80*k,.88*k,.95*k,k,k,k,.97*k,.88*k],L=L);fixn(r)
        if openall:return r
        # the closed band under the leaf, seen between the collar points
        S=[]
        for up,inn in((-.22,0.),(.2,.25),(.55,.55),(.86,.85)):
            e=[]
            for t in np.linspace(-open_*1.35,open_*1.35,9):
                rn=Rn(t);r1=min(rn,neckr(1.485,t)+dr);q=rn+(r1-rn)*inn+.0035;e.append((math.sin(t)*q,Yn(t)+.002+h*up,ZN+math.cos(t)*q))
            S.append(e)
        b=loft(S,role,W=wneck,k=[.84*k,.9*k,.92*k,.86*k],L=L);fixn(b);return [r,b]
    n=34;ths=np.linspace(open_,2*np.pi-open_,n);yb=lambda t:1.452+.020*np.sin(t/2)**2;R=[];prof=[(-.006,0),(.0,.5),(.002,1.),(.007,1.08),(.013,.92),(.018,.45),(.021,-.10),(.022,-.30)]
    for i,(o,q) in enumerate(prof):
        e=[]
        for t in ths:
            c=math.cos(t/1.);fr=max(0,math.cos(t))**4;y0=yb(t);r=neckr(1.475,t)+dr;y=y0+h*q if i<4 else y0+h*.92-(h*.92-q*h)*(fall/.044)-(pt*fr*((.92-q)/1.2))
            if i>=6:y=max(y,0)
            e.append((math.sin(t)*(r+o+.010*fr*(i>4)),y,ZN+math.cos(t)*(r+o+.006*fr*(i>4))))
        R.append(e)
    r=loft(R,role,W=wneck,k=[.6*k,.72*k,.85*k,k,k,k,.97*k,.9*k],L=L);fixn(r);return r
def wneck(P):
    W=np.zeros((len(P),19));t=sst(1.44,1.52,P[:,1])*.35;W[:,2]=1-t;W[:,3]=t;return W
def fixn(r,c=None):
    c=np.array([0,1.47,ZN]) if c is None else c;d=(r['P']-c)*[1,0,1]
    e=(d*r['N']).sum()
    if e<0:r['T']=r['T'][:,::-1];r['N']=-r['N']
def use_(n):use(n);return GB
def tieknot(n):
    use(n);z0=ray(GB,0,1.396)+.010;R=[]
    for y,w,d,zz in((1.436,.013,.004,-.012),(1.432,.0175,.009,-.007),(1.416,.0155,.0105,-.001),(1.400,.0115,.008,.002),(1.394,.008,.002,.001)):R.append([(math.sin(a)*w,y,z0+zz+math.cos(a)*d) for a in np.linspace(-1.9,1.9,9)])
    r=loft(R,'tie',W=wneck,k=[.6,.95,1,.9,.6]);
    if r['N'][:,2].sum()<0:r['T']=r['T'][:,::-1];r['N']=-r['N']
    return r
def stand(role,open_=.05,g=None,L=2):   # zip collar
    n=40;ths=np.linspace(open_,2*np.pi-open_,n);R=[];Rn,Yn=nk(g)
    for q,inn,o in((-.12,0,.002),(.25,.30,.003),(.65,.55,.004),(1.,.65,.004),(1.02,.68,.001),(.80,.70,-.003)):
        e=[]
        for t in ths:rn=Rn(t);r=rn+(min(rn,neckr(1.49,t)+.013)-rn)*inn+o;e.append((math.sin(t)*r,Yn(t)+.052*q,ZN+math.cos(t)*r))
        R.append(e)
    r=loft(R,role,W=wneck,k=[.75,.95,1,1,.8,.5],L=L);fixn(r);return r
def hood(L=2,g='hoodie'):   # lies folded on the shoulders and the back, thin where it meets in front
    n=44;ths=np.linspace(.10,2*np.pi-.10,n);R=[];m=10;Rn,Yn=nk(g)
    for i in range(m):
        a=i/(m-1);e=[]
        for t in ths:
            b=math.sin(t/2)**2;b2=max(0,-math.cos(t));w=.007+.030*b**1.3+.016*b2;hh=.012+.034*b;q=a*math.pi*1.05;rn=Rn(t)-.004
            x=rn+w*(1-math.cos(q))*.9;y=Yn(t)-.004+hh*math.sin(min(q,math.pi))**.75;f=1+.10*math.sin(t*5+a*3)*b+.06*math.sin(t*11+a*5)*b;y=Yn(t)-.004+(y-Yn(t)+.004)*f-.085*b2*a**1.7
            px,pz=math.sin(t)*x,ZN+math.cos(t)*x-.010*b2*a;ll,nr,_,_=GB.find_nearest(Ve((px,y,pz)));sd=(Ve((px,y,pz))-ll).dot(nr);mn=.003+.016*b*math.sin(q)**1. if a>.5 else -.01
            if a>.5 and sd<mn:px,y,pz=np.array((px,y,pz))+np.array(nr)*(mn-sd)
            e.append((px,y,pz))
        R.append(e)
    r=loft(R,'top',W=lambda P:np.eye(19)[np.full(len(P),2)],k=[.45,.55,.72,.9,1,1,1,.95,.86,.66],L=L);fixn(r)
    if (r['N'][n*4:n*6,1]).sum()<0:r['T']=r['T'][:,::-1];r['N']=-r['N']
    return r
def cord(bv,s,x0,y1,y0):
    P=[];K=[]
    for i in range(8):
        t=i/7;y=y1+(y0-y1)*t;x=s*(x0+.004*math.sin(t*4));z=(ray(bv,x,y) or .1)+.004;P.append([(x+math.cos(a)*.0026,y,z+math.sin(a)*.0026) for a in np.linspace(0,2*np.pi,5,endpoint=False)])
    r=loft(P,'white',closed=True,L=0);c=r['P'].reshape(8,5,3).mean(1).repeat(5,0);
    if ((r['P']-c)*r['N']).sum()<0:r['T']=r['T'][:,::-1];r['N']=-r['N']
    return r
def vcut(f):   # opens the front
    def e(P,T):c=P[T].mean(1);return T[~((c[:,2]>0)&(np.abs(c[:,0])<f(c[:,1]))&(c[:,1]>.6))]
    return e
if __name__=='__main__':
    D={};want_=sys.argv[2:]
    def put(n,*a):D[n]=[r for q in a if q is not None for r in(q if isinstance(q,list) else[q]) if r is not None]
    VJ=lambda y:np.interp(y,[1.125,1.46],[.0,.058]);VC=lambda y:np.where(y<1.13,.010,np.interp(y,[1.13,1.46],[.010,.078]))
    g=garment('tee')
    if g:put('tee',g,rib(g[0],'neck',.017,.0022));T_=g[0]['bv'];t_=gl('tee');c_=t_['P'][t_['F']].mean(1);k_=(c_[:,2]>.0)&(np.abs(c_[:,0])<np.interp(c_[:,1],[1.10,1.40],[.035,.082]))&(c_[:,1]>.90);v_=np.unique(t_['F'][k_]);ix_=np.zeros(len(t_['P']),int);ix_[v_]=np.arange(len(v_));Pq,Tq=t_['P'][v_],ix_[t_['F'][k_]];Pq=Pq-vnorm(Pq,Tq)*.006;Pd,Td=decim(Pq,Tq,520);it=rec(Pd,Td,wskin(Pd),role='shirt');nr_=rib(g[0],'neck',.017,-.001,'shirt');put('innertee',it,nr_)
    g=garment('knit')
    if g:put('knit',g,rib(g[0],'neck',.020,.003),rib(g[0],'cuffs',.045,.0068),rib(g[0],'hem',.045,.0055))
    def front(bv,y0,pk=1,L=2):
        b=[patch(bv,1.402,y0,-.014,.014,.0026,'top',18,3,L=2)]+[disc(bv,0,y,.0052,.0042,'btn') for y in np.arange(1.385,y0+.03,-.085)]
        return b+([patch(bv,1.315,1.205,.050,.118,.0022,'top',6,4,k=.97,L=0),patch(bv,1.315,1.300,.050,.118,.0032,'top',2,4,k=.92,L=0)] if pk else [])
    for n,y0 in(('shirt',.845),('tuck',.975),('stuck',.975)):
        g=garment(n)
        if g:put(n,g,collar('top',g=use(n),open_=.16),front(g[0]['bv'],y0,not fem),rib(g[0],'cuffs',.055 if n!='stuck' else .02,.002,'top') )
        if g and n in('tuck','stuck'):
            bv=g[0]['bv'];tw=lambda t:.012+.014*min(1,t*1.25)*(1 if t<.93 else (1-t)/.07);put('tie',patch(bv,1.398,1.0,lambda t:-tw(t),tw,lambda t:.010+.004*math.sin(t*3),'tie',22,4,bulge=.003),tieknot(n)) if n=='tuck' else 0
            put(n+'_work',[patch(bv,1.300,1.215,s*.082-.036,s*.082+.036,.0045,'top',5,4,k=.97) for s in(-1,1)]+[patch(bv,1.306,1.282,s*.082-.038,s*.082+.038,.0075,'top',2,4,k=.93) for s in(-1,1)]+[disc(bv,s*.082,1.290,.004,.0095,'btn') for s in(-1,1)])
            put(n+'_cop',patch(bv,1.352,1.322,.062,.096,.009,'metal',3,4,bulge=.003),patch(bv,1.340,1.330,-.112,-.062,.008,'metal',2,3))
    g=garment('hoodie')
    if g:
        bv=g[0]['bv'];use('hoodie');put('hoodie',g,hood(),rib(g[0],'cuffs',.055,.0072),rib(g[0],'hem',.055,.0085),patch(bv,1.085,.955,lambda t:-(.085+.035*min(1,t*1.6)),lambda t:.085+.035*min(1,t*1.6),.007,'top',7,8,k=.98),[cord(bv,s,.030,1.440,1.27) for s in(-1,1)])
    g=garment('blouson')
    if g:
        bv=g[0]['bv'];put('blouson',g,stand('top',g='blouson'),rib(g[0],'cuffs',.045,.0025),rib(g[0],'hem',.05,.0055),patch(bv,1.452,.90,-.008,.008,.0030,'trim',20,2),patch(bv,1.452,.90,-.0032,.0032,.0052,'metal',20,2,L=0),[patch(bv,1.09,.98,s*.105-.006,s*.105+.006,.003,'trim',4,2,L=0) for s in(-1,1)])
    g=garment('jacket',edit=vcut(lambda y:np.where(y>1.125,VJ(y)+.012,-1)))
    if g:
        bv=g[0]['bv'];yb=1.115;C=lambda t:.056*(1-t)
        lap=[patch(bv if 0 else BVW,1.462,yb-.02,*((lambda t:.052*(1-t)+.001,lambda t:(.074+.034*min(1,t/.28)) if t<.28 else (.108-.014*(t-.28)/.05) if t<.33 else .094*(1-(t-.33)/.67)+.004) if s>0 else (lambda t:-((.074+.034*min(1,t/.28)) if t<.28 else (.108-.014*(t-.28)/.05) if t<.33 else .094*(1-(t-.33)/.67)+.004),lambda t:-(.052*(1-t)+.001))),.010,'top',26,5,k=.95) for BVW in[BVHTree.FromPolygons([Ve(p) for p in gl('jacket')['P']],[tuple(map(int,t)) for t in gl('jacket')['F']])] for s in(-1,1)]
        back=collar('top',.95,h=.024,g=use('jacket'),openall=1,pt=0,k=.96);put('jacket',g,lap,back,patch(bv,yb,.812,-.0012,.0012,.0035,'dark',12,1,L=0),[disc(bv,.012,y,.0085,.005,'btn',n=10) for y in(yb-.02,yb-.11)],[patch(bv,.985,.955,s*.115-.042,s*.115+.042,.004,'top',3,5,k=.92) for s in(-1,1)],patch(bv,1.300,1.284,.066,.118,.003,'top',2,4,k=.85,L=0),rib(g[0],'cuffs',.004,.001,'dark',full='jacket'))
        d=gl('jacket');sb=BVHTree.FromPolygons([Ve(p) for p in P_],Fb_);t_=gl('tuck');c_=t_['P'][t_['F']].mean(1);k_=(c_[:,2]>.0)&(np.abs(c_[:,0])<np.interp(c_[:,1],[1.09,1.40,1.46],[.022,.074,.10]))&(c_[:,1]>1.05);v_=np.unique(t_['F'][k_]);ix_=np.zeros(len(t_['P']),int);ix_[v_]=np.arange(len(v_));Pd,Td=decim(t_['P'][v_],ix_[t_['F'][k_]],420);Pd=Pd-vnorm(Pd,Td)*(.002+.012*sst(.030,.062,np.abs(Pd[:,0]))+.008*sst(1.17,1.12,Pd[:,1]))[:,None];put('vshirt',rec(Pd,Td,wskin(Pd),role='shirt'),collar('shirt',.16,g=use('tuck'),short=1));put('vtie',patch(use_('tuck'),1.398,1.07,lambda t:-(.012+.013*min(1,t*1.3)),lambda t:.012+.013*min(1,t*1.3),.010,'tie',14,4,bulge=.003),tieknot('tuck'));put('pin',disc(bv,.080,1.330,.006,.014,'metal'))
        put('cuffshirt',[r for r in rib(g[0],'cuffs',.03,-.006,'shirt',full='jacket')])
    def cband():
        Rn,Yn=nk('cardi');ths=np.linspace(.62,2*np.pi-.62,30);r=loft([[(math.sin(t)*(Rn(t)+o),Yn(t)+y,ZN+math.cos(t)*(Rn(t)+o)) for t in ths] for o,y in((-.004,-.002),(-.003,.008),(.004,.010),(.012,.004),(.016,-.006))],'top',W=wneck,k=[.6,.9,.95,.95,.8]);fixn(r);return r
    g=garment('cardi',edit=vcut(lambda y:VC(y)))
    if g:
        BV=(lambda d:BVHTree.FromPolygons([Ve(p) for p in d['P']],[tuple(map(int,t)) for t in d['F']]))(gl('cardi'));put('cardi',g,[patch(BV,1.462,.872,*((lambda t:float(VC(1.462-.59*t))-.004,lambda t:float(VC(1.462-.59*t))+.020) if s>0 else(lambda t:-float(VC(1.462-.59*t))-.020,lambda t:-float(VC(1.462-.59*t))+.004)),.004,'top',30,3,k=.93) for s in(-1,1)],[disc(BV,.022,y,.007,.007,'btn') for y in np.arange(1.10,.89,-.070)],rib(g[0],'cuffs',.05,.0068,full='cardi'),rib(g[0],'hem',.05,.0055,full='cardi',cut=VC),cband())
        fixn(D['cardi'][-1])
    g=garment('gi',edit=vcut(lambda y:np.where(y>1.10,np.interp(y,[1.10,1.24,1.46],[-1.,.0,.050]),-1)))
    if g:
        BV=(lambda d:BVHTree.FromPolygons([Ve(p) for p in d['P']],[tuple(map(int,t)) for t in d['F']]))(gl('gi'));bv=BV;d=gl('gi');BVt=BVHTree.FromPolygons([Ve(p) for p in d['P']],[tuple(map(int,t)) for t in d['F'] if d['arm'][t].mean()<.3])
        L_=[patch(BV,1.468,yl,lambda t,s=s,m=m:s*(.060-.125*t*m)-.027,lambda t,s=s,m=m:s*(.060-.125*t*m)+.027,o,'top',24,4,k=.94) for s,o,yl,m in((1,.006,1.235,.532),(-1,.012,1.03,1.))]
        put('gi',g,L_,collar('top',.95,h=.022,g=use('gi'),openall=1,pt=0,k=.94),patch(BB,1.425,1.24,-.055,.055,.004,'shirt',6,5),around(BVt,(1.033,1.025,.995,.987),(.004,.012,.012,.004),'belt',[.7,1,1,.7]),patch(BV,1.030,.990,-.030,.030,.020,'belt',4,5,bulge=.008),[patch(BV,1.0,.80,lambda t,s=s:s*(.014+.055*t)-.017,lambda t,s=s:s*(.014+.055*t)+.017,.018,'belt',8,3) for s in(-1,1)])
    for n in('slacks','jeans','wide','sweat','trunks','skirt'):
        g=garment(n,2600,520,'pants')
        if not g:continue
        bv=g[0]['bv'];y={'jeans':.975,'trunks':.968}.get(n,.985);w=around(bv,(y+.012,y+.008,y-.026,y-.030),(-.002,.0035,.0035,.0005),'pants' if n!='trunks' else 'white',[.7,1,1,.7]);put(n,g,w)
        if n=='jeans':   # the half apron of the izakaya staff, over an untucked shirt
            tb=BVHTree.FromPolygons([Ve(p) for p in gl('tee')['P']],[tuple(map(int,t)) for t in gl('tee')['F']]) if os.path.exists(f'g_{SX}_tee.npz') else bv;R=[];K=[];ys_=np.linspace(1.0,.50,16);th_=np.linspace(-1.95,1.95,30);r0=None
            for i,y_ in enumerate(ys_):
                q=np.array([max(np.hypot(*ringw(y_,b,.009,t)[[0,2]]) for b in((tb,bv) if y_>.88 else (bv,)))*(1 if abs(ringw(y_,bv,0,t)[1])<9 else 1) for t in th_]);q=nd.gaussian_filter1d(q,2.);r0=q if r0 is None else np.maximum(q,r0*.985);d_=1-(y_-.5)/.5;w_=r0+d_*.010*np.sin(th_*7+1)*np.abs(np.cos(th_*.6))+.004*d_
                R.append(np.stack([np.sin(th_)*w_,np.full(30,y_),np.cos(th_)*w_],1));K.append(.80+.20*np.cos(np.gradient(w_)*60))
            ap=loft(R,'card',W=lambda P:wskin(P,None,True),k=K);
            if ap['N'][:,2].sum()<0:ap['T']=ap['T'][:,::-1];ap['N']=-ap['N']
            wb=around(tb,(1.004,1.0,.966,.962),(.008,.013,.013,.008),'card',[.6,.9,.9,.6]);put('apron',ap,wb)
        if n in('slacks','jeans'):put(n+'_belt',around(bv,(y+.006,y+.003,y-.021,y-.024),(.003,.0085,.0085,.003),'belt',[.6,1,1,.6]),patch(bv,y+.007,y-.026,-.020,.020,.0125,'metal',2,4))
    if want_:sys.exit()
    # ---- skin: hands, bare arms, trunk, legs
    def skin(n,pick,t0,t1,tuck=None):
        ff=[f for f in Fb_ if pick(P_[list(f)].mean(0),ARMB[list(f)].mean())];gv=sorted({j for f in ff for j in f});ix={v:k for k,v in enumerate(gv)};P=P_[gv];T=fan([tuple(ix[j] for j in f) for f in ff]);o=[]
        for L,t in((0,t0),(1,t1)):
            Q,Tq=decim(P,T,t);i=cKDTree(P_).query(Q)[1];Q=Q-NB[i]*tuck(Q,i)[:,None] if tuck else Q;o.append(rec(Q,Tq,W_b[i],NB[i],role='skin',L=L))
        D[n]=o
    skin('hand',lambda c,a:a>.5 and A_.v(c)>.49,2400,260);te=gl('tee');ea=te['P'][te['arm']>.5];vh=float(np.percentile([A_.v(p) for p in ea],99));print('sleeve ends at',round(vh,3))
    va=lambda Q:np.array([A_.v(p) for p in Q])
    skin('arm',lambda c,a:a>.5 and A_.v(c)>.09,3400,420,lambda Q,i:.012*sst(vh-.005,vh-.05,va(Q)));skin('bare',lambda c,a:(a>.5) or(c[1]>.93 and c[1]<1.50),6400,900,lambda Q,i:.018*sst(1.0,.985,Q[:,1])*(ARMB[i]<.5));skin('legs',lambda c,a:a<.5 and abs(c[0])<.205 and .078<c[1]<.74,4200,600,lambda Q,i:.016*sst(.655,.685,Q[:,1]));skin('feet',lambda c,a:a<.5 and c[1]<.10,2600,420)
    pickle.dump({n:[{k:v for k,v in r.items() if k not in('bv','hi')} for r in l] for n,l in D.items()},open(f'p_{SX}.pkl','wb'));json.dump(SLOT,open(f'slots_{SX}.json','w'));print({n:sum(len(r['T']) for r in l if r['L']!=1) for n,l in D.items()})
