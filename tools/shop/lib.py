# small numpy modeller, game coordinates (x right, y up, z towards the kitchen's south wall), metres
import numpy as np,json,math,random,os
from contextlib import contextmanager
D=os.path.dirname(os.path.abspath(__file__))+'/';pi=math.pi;SH=os.environ.get('SH','konbini');ATL=dict(konbini='a',super='f',police='g',vbase='h',bpan='h',karaoke='i',lab='j',arms='m',stk='c',plk='d',apt='p',apg='p',cab='p',krm='q',krh='q',kra='q',skz='r',jjb='s',kgh='s',wcr='p',wcl='p',sta='c',stu='c',ste='c',pla='d',plu='d',ple='d',trn='d',gym='e',edt='t',eda='t',eds='t').get(SH,'b');PR=json.load(open(D+f'tx/prt_{ATL}.json'));GA=json.load(open(D+'tx/gain.json'))
TS=dict(wood=1.0,hino=.8,plas=1.2,ston=1.6,qtil=1.2,wtil=.8,stel=.6,tata=.5,clot=.25,flat=.5,prt=1,vinl=1.8,conc=2.4,leat=.5,bric=.88,cobb=2.4,rubb=2.8,ashl=2.4,slat=2.0,gras=2.2)
OUT=[];GR=[0];ST=[np.eye(4)]
def rot(rx=0,ry=0,rz=0):
    cx,sx,cy,sy,cz,sz=math.cos(rx),math.sin(rx),math.cos(ry),math.sin(ry),math.cos(rz),math.sin(rz)
    return np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
@contextmanager
def at(x=0,y=0,z=0,ry=0,s=1,rx=0,rz=0):
    M=np.eye(4);M[:3,:3]=rot(rx,ry,rz)*np.asarray(s);M[:3,3]=(x,y,z);ST.append(ST[-1]@M)
    try:yield
    finally:ST.pop()
@contextmanager
def grp(g):
    GR.append(g)
    try:yield
    finally:GR.pop()
def lin(c):
    if isinstance(c,int):c=((c>>16)/255,(c>>8&255)/255,(c&255)/255)
    return np.array([max(v,0)**2.2 for v in c])
def M(tex,tint=None,rough=.5,metal=0,e=None,gl=0):
    """tint = the mean colour the surface should have; e=(kind,strength): kind 0 goes with the shop lights, 1 always on"""
    if tex=='prt':t=lin(tint) if tint is not None else np.ones(3)
    else:t=(lin(tint)/np.array(GA[tex])) if tint is not None else np.ones(3)
    return dict(tex=tex,t=t,r=rough,m=metal,e=e,gl=gl)
def smooth(P,F,ang):
    T=P[F];n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(n,axis=1,keepdims=True);u=n/np.maximum(l,1e-14);_,inv=np.unique(np.round(P,6),axis=0,return_inverse=True);inv=inv.ravel()
    e1=T[:,[1,2,0]]-T;e2=T[:,[2,0,1]]-T;a=np.arccos(np.clip((e1*e2).sum(2)/np.maximum(np.linalg.norm(e1,axis=2)*np.linalg.norm(e2,axis=2),1e-14),-1,1))  # corner angles
    cv=inv[F].ravel();cf=np.repeat(np.arange(len(F)),3);w=a.ravel();o=np.argsort(cv,kind='stable');cv,cf,w=cv[o],cf[o],w[o];N=np.empty((len(cv),3));st=np.r_[0,np.nonzero(np.diff(cv))[0]+1,len(cv)];c=math.cos(math.radians(ang))
    for i in range(len(st)-1):
        s=slice(st[i],st[i+1]);U=u[cf[s]];k=(U@U.T>c).astype(float);N[s]=k@(U*w[s][:,None])
    R=np.empty_like(N);R[o]=N;l=np.linalg.norm(R,axis=1,keepdims=True);R=np.where(l>1e-9,R/np.maximum(l,1e-9),u.repeat(3,0));return R.reshape(-1,3,3)
def add(P,F,m,U=None,N=None,ang=42,g=None,name=''):
    """F triangles; U per corner (n,3,2) in texture tiles or None -> box projection with the grain along axis g"""
    P=np.asarray(P,float);F=np.asarray(F,int)
    T=P[F];nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);k=np.linalg.norm(nn,axis=1)>1e-12;F=F[k];T=T[k];nn=nn[k];U=None if U is None else np.asarray(U,float)[k];N=None if N is None else np.asarray(N,float)[k]
    if N is None:N=smooth(P,F,ang)
    if U is None:
        ext=P.max(0)-P.min(0);g=int(np.argmax(ext)) if g is None else 'xyz'.index(g);a=np.argmax(np.abs(nn),1);U=np.empty((len(F),3,2));off=np.array([random.random(),random.random()])
        for ax in range(3):
            q=a==ax;o=[i for i in range(3) if i!=ax];v=g if g in o else (1 if ax!=1 else 2);u=[i for i in o if i!=v][0];U[q]=np.stack([T[q][...,u],T[q][...,v]],-1)/TS[m['tex']]+(off if m['tex']!='wtil' else 0)
    A=ST[-1];L=A[:3,:3];T=T@L.T+A[:3,3];iv=np.linalg.inv(L).T;N=N@iv.T;N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-12)
    if np.linalg.det(L)<0:T=T[:,::-1];N=N[:,::-1];U=U[:,::-1]
    OUT.append(dict(T=T,N=N,U=U,m=m,g=GR[-1],n=name))
_B={}
def box(w,h,d,m,x,y,z,b=.003,g=None,r=None):
    b=min(b,w*.3,h*.3,d*.3);H=np.array([w,h,d])/2;V=[];N=[];F=[]
    if b<.0006:
        for ax in range(3):
            for s in(-1,1):
                o=[(ax+1)%3,(ax+2)%3];n0=len(V)
                for u,v in((-1,-1),(1,-1),(1,1),(-1,1)):p=np.zeros(3);p[ax]=s*H[ax];p[o[0]]=u*H[o[0]];p[o[1]]=v*H[o[1]];V.append(p);q=np.zeros(3);q[ax]=s;N.append(q)
                f=[(0,1,2),(0,2,3)];F+=[tuple(n0+i for i in(t if s>0 else t[::-1])) for t in f]
    else:
        I={}
        for ax in range(3):
            for c in range(8):
                sg=[1 if c>>i&1 else -1 for i in range(3)];p=np.array(sg)*(H-b);p[ax]=sg[ax]*H[ax];I[ax,c]=len(V);V.append(p);q=np.zeros(3);q[ax]=sg[ax];N.append(q)
        def quad(a,b_,c,d_,nd):
            q=np.cross(V[b_]-V[a],V[c]-V[a]);t=[(a,b_,c),(a,c,d_)]
            F.extend(t if q@nd>0 else [k[::-1] for k in t])
        for ax in range(3):
            o=[(ax+1)%3,(ax+2)%3]
            for s in(0,1):
                c=lambda u,v:(s<<ax)|(u<<o[0])|(v<<o[1]);nd=np.zeros(3);nd[ax]=2*s-1;quad(I[ax,c(0,0)],I[ax,c(1,0)],I[ax,c(1,1)],I[ax,c(0,1)],nd)
            a,b2=o   # edges along ax between faces a and b2
            for su in(0,1):
                for sv in(0,1):
                    c0=(su<<a)|(sv<<b2);c1=c0|(1<<ax);nd=np.zeros(3);nd[a]=2*su-1;nd[b2]=2*sv-1;quad(I[a,c0],I[a,c1],I[b2,c1],I[b2,c0],nd)
        for c in range(8):
            nd=np.array([1 if c>>i&1 else -1 for i in range(3)],float);t=(I[0,c],I[1,c],I[2,c]);q=np.cross(V[t[1]]-V[t[0]],V[t[2]]-V[t[0]]);F.append(t if q@nd>0 else t[::-1])
    V=np.array(V);N=np.array(N);F=np.array(F)
    with at(x,y,z,*( (r[1],1,r[0],r[2]) if r else (0,))):add(V,F,m,N=N[F],g=g)
def lathe(pr,m,x,y,z,seg=20,r=None,a0=0,a1=2*pi,uv=None,ang=42,sc=(1,1)):
    """profile (radius,height); uv=(u0,v0,u1,v1) wraps a printed picture once around"""
    pr=np.asarray(pr,float);n=len(pr);a=np.linspace(a0,a1,seg+1);P=np.stack([np.outer(pr[:,0],np.sin(a))*sc[0],np.repeat(pr[:,1:2],seg+1,1),np.outer(pr[:,0],np.cos(a))*sc[1]],-1).reshape(-1,3)
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))];F=[];rm=max(pr[:,0].max(),.01);W=(a1-a0)*rm/TS[m['tex']]
    u=(a-a0)/(a1-a0);v=L/max(L[-1],1e-9)
    if uv:UV=np.stack([np.tile(uv[0]+(uv[2]-uv[0])*u,(n,1)),np.repeat((uv[1]+(uv[3]-uv[1])*v)[:,None],seg+1,1)],-1).reshape(-1,2)
    else:UV=np.stack([np.tile(u*max(1,round(W)) if W>.75 else u*W,(n,1)),np.repeat(L[:,None]/TS[m['tex']],seg+1,1)],-1).reshape(-1,2)
    i,k=np.meshgrid(np.arange(n-1),np.arange(seg),indexing='ij');q=(i*(seg+1)+k).ravel();s=seg+1;F=np.concatenate([np.stack([q,q+1,q+s+1],1),np.stack([q,q+s+1,q+s],1)])
    with at(x,y,z,*((r[1],1,r[0],r[2]) if r else (0,))):add(P,F,m,U=UV[F],ang=ang)
def cyl(rt,rb,h,m,x,y,z,seg=16,b=.002,r=None,ang=42):
    b=min(b,h*.4,max(rt,rb)*.4);lathe([(0,-h/2),(rb-b,-h/2),(rb,-h/2+b),(rt,h/2-b),(max(rt-b,0),h/2),(0,h/2)],m,x,y,z,seg,r,ang=ang)
def tube(pts,ra,m,seg=8,res=5,caps=True):
    P=np.asarray(pts,float);n=len(P)
    if n>2 and res>1:
        S=[]
        for i in range(n-1):
            p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)]
            for k in range(res):t=k/res;S.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
        S.append(P[-1]);S=np.array(S)
    else:S=P
    if hasattr(ra,'__len__'):ra=np.interp(np.linspace(0,1,len(S)),np.linspace(0,1,len(ra)),ra)
    V=[];U=[];up=None;ln=0
    for i,p in enumerate(S):
        t=S[min(i+1,len(S)-1)]-S[max(i-1,0)];t=t/np.linalg.norm(t);ln+=np.linalg.norm(p-S[i-1]) if i else 0
        if up is None:up=np.cross(t,[0,1,0] if abs(t[1])<.9 else [1,0,0]);up/=np.linalg.norm(up)
        up=up-t*(up@t);up/=np.linalg.norm(up);sd=np.cross(t,up);rr=ra[i] if hasattr(ra,'__len__') else ra
        for k in range(seg+1):a=k/seg*2*pi;V.append(p+(up*math.cos(a)+sd*math.sin(a))*rr);U.append((k/seg*max(rr*6.28,.02)/TS[m['tex']],ln/TS[m['tex']]))
    F=[]
    for i in range(len(S)-1):
        for k in range(seg):a=i*(seg+1)+k;F+=[(a,a+1,a+seg+2),(a,a+seg+2,a+seg+1)]
    if caps:
        for e,fl in((0,1),((len(S)-1)*(seg+1),0)):F+=[((e,e+k+1,e+k) if fl else (e,e+k,e+k+1)) for k in range(1,seg-1)]
    F=np.array(F);U=np.array(U);add(V,F,m,U=U[F],ang=60)
def loft(R,m,x,y,z,n=4,ry=0,cap=(1,1),ang=42,g=None,rx=0,rz=0,wob=None):
    """rings (w,d,r,h[,cx,cz]): rounded rectangles stacked upwards"""
    V=[];F=[];N=4*(n+1)
    for q in R:
        w,d,r,h=q[:4];cx,cz=(tuple(q[4:])+(0,0))[:2];r=min(r,w/2,d/2)
        for c,(sx,sz) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
            for k in range(n+1):a=(c+k/n)*pi/2;V.append((cx+sx*(w/2-r)+math.cos(a)*r,h,cz+sz*(d/2-r)+math.sin(a)*r))
    for i in range(len(R)-1):
        for k in range(N):a=i*N+k;b=i*N+(k+1)%N;F+=[(a,b+N,b),(a,a+N,b+N)]
    if cap[0]:F+=[(0,k,k+1) for k in range(1,N-1)]
    if cap[1]:o=(len(R)-1)*N;F+=[(o,o+k+1,o+k) for k in range(1,N-1)]
    V=np.array(V);
    if wob is not None:V=wob(V)
    with at(x,y,z,ry,1,rx,rz):add(V,F,m,ang=ang,g=g)
def prism(pts,d,m,x,y,z,ry=0,g=None,ang=30,rx=0,rz=0):
    """convex-ish outline (x,y) counter-clockwise, extruded along z by d"""
    p=np.array(pts,float);n=len(p);V=np.concatenate([np.c_[p,np.full(n,d/2)],np.c_[p,np.full(n,-d/2)]]);F=[(0,i,i+1) for i in range(1,n-1)]+[(n,n+i+1,n+i) for i in range(1,n-1)]
    for i in range(n):j=(i+1)%n;F+=[(i,n+i,n+j),(i,n+j,j)]
    with at(x,y,z,ry,1,rx,rz):add(V,F,m,ang=ang,g=g)
def pic(name,w,h,x,y,z,ry=0,rx=0,rz=0,m=None,rough=.7,e=None,curl=0,tint=None):
    """printed sheet facing +z before rotation; h=0 keeps the picture's proportions"""
    u=PR[name];h=h or w/u[4];m=m or M('prt',tint,rough,0,e);k=4 if curl else 1;V=[];U=[]
    for i in range(k+1):
        v=i/k;zz=curl*(1-v)**2
        for s in(0,1):V.append(((s-.5)*w,(v-.5)*h,zz));U.append((u[0]+(u[2]-u[0])*s,u[1]+(u[3]-u[1])*v))
    F=[]
    for i in range(k):a=i*2;F+=[(a,a+1,a+3),(a,a+3,a+2)]
    F=np.array(F);U=np.array(U)
    with at(x,y,z,ry,1,rx,rz):add(V,F,m,U=U[F])
def label(name,r,x,y,z,h,arc,ry=0,seg=8,rough=.6):
    u=PR[name];lathe([(r,0),(r,h)],M('prt',None,rough),x,y,z,seg,(0,ry,0),-arc/2,arc/2,uv=u)
def quad(P,m,U=None,g=None):
    P=np.array(P,float);F=np.array([(0,1,2),(0,2,3)]);add(P,F,m,U=None if U is None else np.array(U)[F],g=g)
def surf(f,nu,nv,m,uvm=None,two=0,ang=70):
    """f(u,v)->point, u,v in 0..1; uvm metres"""
    V=[];U=[];w,h=uvm or (1,1)
    for j in range(nv+1):
        for i in range(nu+1):V.append(f(i/nu,j/nv));U.append((i/nu*w/TS[m['tex']],j/nv*h/TS[m['tex']]) if m['tex']!='prt' else (m['uv'][0]+(m['uv'][2]-m['uv'][0])*i/nu,m['uv'][1]+(m['uv'][3]-m['uv'][1])*j/nv))
    F=[]
    for j in range(nv):
        for i in range(nu):a=j*(nu+1)+i;F+=[(a,a+1,a+nu+2),(a,a+nu+2,a+nu+1)]
    F=np.array(F);U=np.array(U);add(V,F,m,U=U[F],ang=ang)
    if two:add(V,F[:,::-1],m,U=U[F[:,::-1]],ang=ang)
def blob(r,m,x,y,z,sc=(1,1,1),seed=0,am=.25,nu=8,nv=5,ry=0):
    rr=random.Random(seed);ph=[rr.uniform(0,6.28) for _ in range(6)]
    def f(u,v):
        a=-u*2*pi;b=(v-.5)*pi;k=1+am*(math.sin(2*a+ph[0])*math.cos(b)*.5+math.sin(3*a+ph[1]+b*2)*math.cos(b)*.35+math.sin(b*3+ph[2])*.3);return(math.cos(a)*math.cos(b)*r*k*sc[0],math.sin(b)*r*k*sc[1],math.sin(a)*math.cos(b)*r*k*sc[2])
    with at(x,y,z,ry):surf(f,nu,nv,m,(r*6,r*3))
