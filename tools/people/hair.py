# hair: guides grown over the skull along a style's flow, turned into ribbons of painted strands
import numpy as np;from PIL import Image,ImageDraw;from scipy.spatial import cKDTree
def strands(W=1024,H=512,n=8,seed=5):
    r=np.random.RandomState(seed);S=3;im=Image.new('RGBA',(W*S,H*S),(0,0,0,0));w=W*S/n
    for c in range(n):
        dens=[330,330,280,280,170,120,60,26][c];d=ImageDraw.Draw(im);st=[]
        for k in range(dens):
            u=r.uniform(.05,.95);L=r.uniform(.60,1.0) if c<4 else r.uniform(.40,1.0);v0=0 if c<6 else r.uniform(0,.1);st.append((r.rand(),u,L,v0,r.uniform(-.10,.10),r.uniform(-.07,.07),r.uniform(0,6),r.uniform(95,240)))
        for _,u,L,v0,b,a,ph,g in sorted(st):
            pts=[];m=14
            for i in range(m+1):
                t=i/m;v=v0+(L-v0)*t;uu=u+(.5-u)*.45*t**2.2+b*np.sin(t*2.2+ph)*.35*t+a*t*t*.5;pts.append((c*w+w*np.clip(uu,.03,.97),v*H*S))
            for i in range(m):
                t=i/m;wd=max(1,int(S*(1.9 if c<6 else 1.3)*(1-.6*t)));q=int(g*(.78+.22*np.sin(t*3+ph)));d.line(pts[i:i+2],fill=(q,q,q,255),width=wd)
    im=im.resize((W,H),Image.LANCZOS);a=np.asarray(im).astype(float);al=a[...,3:]/255;col=a[...,:3]/np.maximum(al,.02)
    # colour bleeds under the transparent parts
    from scipy import ndimage as nd
    ii=nd.distance_transform_edt(al[...,0]<.3,return_distances=False,return_indices=True);col=col[tuple(ii)];return np.concatenate([np.clip(col,0,255),al*255],2).astype('uint8')
def nz(v):return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
class Skull:
    def __init__(s,P,N,E,body=None):
        s.P,s.N,s.E=P,N,np.array(E);s.t=cKDTree(P)
    def near(s,q):
        d,i=s.t.query(q,k=4);w=1/(d+1e-3)**2;w/=w.sum(-1,keepdims=True);n=nz((s.N[i]*w[...,None]).sum(-2));p=(s.P[i]*w[...,None]).sum(-2);return p,n,((q-p)*n).sum(-1)
def hairline(th,E,high=0,nape=-.95):
    return E[1]+np.interp(np.abs(th),[0,.35,.62,.80,.98,1.12,1.32,1.50,1.95,2.3,np.pi],[.60+high,.60+high,.55+high,.36+high*.6,.26,-.22,-.16,.36,-.10,-.62,nape])
def grow(sk,style,seed=1):
    r=np.random.RandomState(seed);E=sk.E;C=np.array([0,0,.05]);o=[]
    P=sk.P;ax=np.array([0,0,.12]);th=np.arctan2(P[:,0],P[:,2]-ax[2]);ok=(P[:,1]>hairline(th,E,style.get('high',0),style.get('nape',-.95)))&(sk.N[:,1]>-.75)&(P[:,1]>E[1]-1.15)
    ear=(np.abs(P[:,0])>.80*np.abs(P[ok,0]).max())&(P[:,1]<E[1]+.18)&(np.abs(th)>1.15)&(np.abs(th)<1.8);ok&=~ear
    S=P[ok];SN=sk.N[ok]
    # even roots
    n=style.get('n',220);best=[r.randint(len(S))];d=np.full(len(S),9.)
    cand=[];tri=S
    jit=np.concatenate([S+r.normal(0,.05,S.shape) for _ in range(6)]);p,nn,_=sk.near(jit);tt=np.arctan2(p[:,0],p[:,2]-.12);k=p[:,1]>hairline(tt,E,style.get('high',0),style.get('nape',-.95))+.01;p=p[k];nn=nn[k]
    er=(np.abs(p[:,0])>.80)&(p[:,1]<E[1]+.2)&(np.abs(np.arctan2(p[:,0],p[:,2]-.12))>1.1)&(np.abs(np.arctan2(p[:,0],p[:,2]-.12))<1.85);p=p[~er];nn=nn[~er]
    d=np.full(len(p),9.);i=r.randint(len(p));R=[]
    for _ in range(n):
        R.append(i);d=np.minimum(d,np.linalg.norm(p-p[i],axis=1)/style.get('dens',lambda q,E:np.ones(len(q)))(p,E));i=int(np.argmax(d))
    out=[]
    for i in R:
        q=p[i].copy();nr=nn[i];rel=q-E;L=style['len'](q,rel,r);m=style.get('seg',6);ds=L/m;lay=r.uniform(*style.get('off',(.03,.11)));
        if style.get('part') and abs(q[0])<.22 and rel[1]>.3:q=q-np.array([np.sign(q[0])*.085,0,0]);q=sk.near(q[None])[0][0]+nr*.012;
        pts=[q-nr*.01];v=nz(style['flow'](q,rel,nr,0,r)+nr*style.get('lift',.5));j=r.normal(0,1,3);ns=[nr]
        for k in range(m):
            t=(k+1)/m;f=style['flow'](q if not style.get('part') or abs(q[0])>.1 else np.array([.1*np.sign(p[i][0]),q[1],q[2]]),q-E,ns[-1],t,r)+j*style.get('mess',.08);_,n0,_=sk.near(q[None]);n0=n0[0];f=f-n0*(f@n0)*(1 if t<.8 or style.get('hug') else .3);v=nz(v*style.get('stiff',.45)+nz(f)*(1-style.get('stiff',.45))+np.array([0,-1,0])*style.get('g',.1)*t);q=q+v*ds
            pp,n0,h=sk.near(q[None]);pp,n0,h=pp[0],n0[0],h[0];mn=lay*min(1,.5+t*2)+style.get('vol',lambda q,E:0)(q,E)
            if h<mn:q=q+n0*(mn-h)
            elif style.get('hug') and h>mn+.02:q=q-n0*(h-mn)*.6
            pts.append(q.copy());ns.append(n0)
        pts=np.array(pts)
        for _ in range(3):pts[1:-1]=pts[1:-1]*.4+(pts[:-2]+pts[2:])*.3
        pp,n0,h=sk.near(pts[1:]);mn=lay*.8;pts[1:]+=n0*np.clip(mn-h,0,.3)[:,None]*np.linspace(.4,1,len(h))[:,None]
        out.append((pts,np.array(ns),lay,style.get('w',.17)*r.uniform(.8,1.25)))
    return out
def cards(gs,E,seed=2,cols=(0,1,2,3,4,5)):
    r=np.random.RandomState(seed);P=[];N=[];U=[];K=[];T=[]
    mx=max(g[2] for g in gs)
    for pts,ns,lay,w in gs:
        b=sum(map(len,P));m=len(pts);tg=np.gradient(pts,axis=0);sd=nz(np.cross(tg,ns));c=r.choice(cols);fl=r.rand()<.5
        for s in(-1,1):
            pass
        ws=w*np.interp(np.linspace(0,1,m),[0,.25,.75,1],[.75,1,1,.75]);cu=ws[:,None]*.10*ns
        L=pts-sd*ws[:,None]/2-cu;R=pts+sd*ws[:,None]/2-cu;Q=np.empty((2*m,3));Q[0::2]=L;Q[1::2]=R;P.append(Q)
        cen=np.array([0,E[1]+.15,.12]);nn=nz(nz(pts-cen)*.75+ns*.6);NN=np.empty((2*m,3));NN[0::2]=nz(nn-sd*.35);NN[1::2]=nz(nn+sd*.35);N.append(NN)
        v=np.linspace(0,1,m);u0,u1=(c+.03)/8,(c+.97)/8
        if fl:u0,u1=u1,u0
        uu=np.empty((2*m,2));uu[0::2]=np.stack([np.full(m,u0),1-v],1);uu[1::2]=np.stack([np.full(m,u1),1-v],1);U.append(uu);ao=(.50+.50*np.interp(v,[0,.35,1],[0,.7,1]))*(.62+.38*min(1,lay/mx));K.append(np.repeat(ao,2))
        for i in range(m-1):T+=[(b+2*i,b+2*i+1,b+2*i+3),(b+2*i,b+2*i+3,b+2*i+2)]
    return np.concatenate(P),np.concatenate(N),np.concatenate(U),np.concatenate(K),np.array(T)
Y=np.array([0,1.,0]);Zv=np.array([0,0,1.]);X=np.array([1.,0,0])
crown=lambda E:np.array([.12,E[1]+1.02,-.42])
def radial(q,rel,n,t,r):c=q-(q-rel)-np.array([.12,1.02,-1.52]);return rel-np.array([.12,1.02,-1.52])
def f_short(q,rel,n,t,r):
    d=radial(q,rel,n,t,r);fr=np.clip((rel[2]+.75)/.6,0,1)*np.clip((rel[1]-.35)/.3,0,1);return nz(d)+X*.55*fr+np.array([0,-.35,0])
def f_side(q,rel,n,t,r):
    s=1 if q[0]<.30 else -1;top=np.clip((rel[1]-.55)/.35,0,1);return np.array([-s*1.0*top,-.55-.5*(1-top),-.38+(.0 if top>.5 else -.2)])+nz(radial(q,rel,n,t,r))*.25
def f_slick(q,rel,n,t,r):return np.array([q[0]*.10,-.25-.35*np.clip(-rel[2]-1.0,0,1),-1.])
def f_down(q,rel,n,t,r):
    s=np.sign(q[0]) if abs(q[0])>.02 else 1;top=np.clip((rel[1]-.45)/.4,0,1);f=np.array([s*1.0*top,-1.+.55*top,-.22*top])
    if q[2]>.35 and abs(q[0])<.92 and rel[1]<.75:f=f+np.array([s*1.5,0,-.9])*np.clip((.95-abs(q[0]))/.25,0,1)
    return f
TIE=np.array([0,.55,-1.62]);LOWT=np.array([0,-.35,-1.42])
def f_pull(T):
    def f(q,rel,n,t,r):
        d=np.array([0,0,0.])+T-(rel+np.array([0,0,1.40-0]));return nz(d)+n*.0
    return f
def gather(E,T,n,seed,lay=(.02,.07)):   # roots all over the head, every lock ends at the tie
    A=E*[0,1,1]+T
    return dict(n=n,seg=8,len=lambda q,rel,r:np.linalg.norm(A-q)*1.12,flow=lambda q,rel,nn,t,r:nz(A-q),off=lay,lift=.25,mess=.02,stiff=.25,g=.0,w=.20,hug=1,nape=-1.0,end=A,dens=lambda q,E:1/(1+1.6*np.clip((q[:,2]-E[2]+.95)/.4,0,1)))
def tail(E,T,n,L,seed=3,sp=.16,wave=.05):
    r=np.random.RandomState(seed);A=E*[0,1,1]+T;o=[]
    for k in range(n):
        a=r.uniform(0,2*np.pi);q=A+np.array([np.cos(a)*.10,np.sin(a)*.10,-.02]);v=np.array([np.cos(a)*.35,np.sin(a)*.30+.15,-1.]);m=9;ds=L*r.uniform(.8,1.05)/m;P=[q.copy()];N=[nz(np.array([np.cos(a),np.sin(a)*.5+.2,-.5]))];off=r.uniform(.3,1)*sp
        for i in range(m):
            t=(i+1)/m;v=nz(v*.55+np.array([0,-1.05*min(1,t*2.2),-.42*(1-t)]));q=q+v*ds;c=A+np.array([0,0,0]);w=q.copy();ax=np.array([np.cos(a)*off*np.sin(np.pi*min(1,.15+t*.75)),0,np.sin(a)*off*.6*np.sin(np.pi*min(1,.15+t*.75))]);P.append(w+ax+np.array([wave*np.sin(t*5+k),0,0]));N.append(nz(np.array([np.cos(a),.1,np.sin(a)-.25])))
        o.append((np.array(P),np.array(N),.1,.20*r.uniform(.8,1.2)))
    return o
def knot(E,T,R=.36,n=46,seed=4):
    r=np.random.RandomState(seed);C=E*[0,1,1]+T+np.array([0,.10,-R*.62]);o=[]
    for k in range(n):
        ax=nz(np.array([r.normal(0,.5),r.normal(0,.5),1.]) if k%3 else r.normal(0,1,3));u=nz(np.cross(ax,[0,1,.2]));w=np.cross(ax,u);a0=r.uniform(0,6.3);h=r.uniform(-.75,.75)*R;rr=np.sqrt(max(R*R-h*h,.01));P=[];N=[]
        for i in range(8):a=a0+i*.36;d=u*np.cos(a)+w*np.sin(a);p=C+ax*h+d*rr*(1+.04*np.sin(i+k));P.append(C+(p-C)*[1,.92,.80]);N.append(nz(p-C))
        o.append((np.array(P),np.array(N),.05+.04*r.rand(),.17))
    return o
def make(sk,st,seed=1):
    E=sk.E;S=mk(E)
    if st in('bun','pony'):
        T=np.array([0,.62 if st=='bun' else .50,-1.72+E[2]*0-0.0]);T=np.array([0,T[1],-1.02-E[2]]);
        g=grow(sk,gather(E,T,230,1),seed);A=E*[0,1,1]+T
        for q in g:   # the last points run together under the tie
            P=q[0];k=np.linspace(0,1,len(P))[:,None]**3;P[:]=P*(1-k)+(A+(P-A)*.12)*k
        r=np.random.RandomState(9);fr=grow(sk,dict(S['bangs'],n=60,len=lambda q,rel,r:(r.uniform(.5,1.0) if (rel[2]>-.6 and rel[1]>.35 and abs(q[0])<.75) else .001)),seed+5) if st=='pony' else []
        side=[x for x in grow(sk,dict(S['long'],n=90,len=lambda q,rel,r:(r.uniform(.7,1.15) if (rel[2]>-.95 and .62<abs(q[0]) and rel[1]>.1) else .001),w=.10),seed+7) if np.linalg.norm(x[0][-1]-x[0][0])>.2]
        fr=[x for x in fr if np.linalg.norm(x[0][-1]-x[0][0])>.2]
        return g+fr+side+(knot(E,T) if st=='bun' else tail(E,T,64,2.5))
    g=grow(sk,S[st],seed);lim=.40 if st=='long' else -.06 if st in('bangs','side') else -.2
    face=lambda x:((np.abs(x[0][:,0])<(.90 if st=='bangs' else .66))&(x[0][:,1]-E[1]<lim)&(x[0][:,1]-E[1]>-1.3)&(x[0][:,2]-E[2]>-.42)).any()
    g=[x for x in g if np.linalg.norm(x[0][-1]-x[0][0])>.05 and not face(x)]
    if st=='bangs':   # locks laid over the middle of the fringe, where the parting would show the skin
        c=[x for x in g if .10<abs(x[0][:,0].mean())<.42 and x[0][-1][2]-E[2]>-.45 and x[0][-1][1]-E[1]<.55];r=np.random.RandomState(5);print('fringe',len(c))
        for k,tx in enumerate(np.linspace(-.52,.52,19)):
            if not c:break
            p,n,l,w=c[k%len(c)];p=p.copy();p[:,0]=tx+(p[:,0]-p[:,0].mean())*.35;q,n0,d=sk.near(p);p=p+n0*np.clip(.09+.012*(k%3)-d,-.05,.3)[:,None];g.append((p,n0,max(l,.10),w*1.1))
    return g
def mk(E):
    F=lambda q:np.clip((q[2]-E[2]+.75)/.5,0,1)
    return {
    'short':dict(n=400,len=lambda q,rel,r:np.clip(1.25-(abs(q[0])>.72)*(rel[1]<.62)*.65,0,1)*(.52+.42*np.clip((rel[1]-.1)/.7,0,1))*r.uniform(.85,1.15),flow=f_short,off=(.03,.13),lift=.55,mess=.16,stiff=.35,g=.10,w=.135,vol=lambda q,E:.05*np.clip((q[1]-E[1]-.4)/.5,0,1)),
    'side':dict(n=380,len=lambda q,rel,r:np.clip(1.25-(abs(q[0])>.72)*(rel[1]<.62)*.75,0,1)*(.45+.55*np.clip((rel[1]-.3)/.5,0,1))*r.uniform(.9,1.1),flow=f_side,off=(.025,.10),lift=.4,mess=.05,stiff=.3,g=.06,w=.135,hug=1,vol=lambda q,E:.07*np.clip((q[1]-E[1]-.5)/.4,0,1)),
    'messy':dict(n=400,len=lambda q,rel,r:(.62+.36*np.clip((rel[1]-.1)/.7,0,1))*r.uniform(.8,1.2),flow=f_short,off=(.05,.20),lift=.8,mess=.38,stiff=.42,g=.18,w=.135,vol=lambda q,E:.07*np.clip((q[1]-E[1]-.2)/.5,0,1)),
    'slick':dict(n=340,len=lambda q,rel,r:(.55+.45*np.clip((rel[1]-.1)/.7,0,1))*r.uniform(.9,1.1),flow=f_slick,off=(.02,.08),lift=.35,mess=.04,stiff=.3,g=.03,w=.135,hug=1),
    'long':dict(n=330,part=1,seg=9,len=lambda q,rel,r:(3.3+.55*rel[1])*r.uniform(.92,1.08),flow=f_down,off=(.03,.13),lift=.3,mess=.05,stiff=.45,g=.5,w=.135,nape=-.80,vol=lambda q,E:.035),
    'bald':dict(n=130,len=lambda q,rel,r:(.001 if (rel[1]>.62 or (rel[2]>-.55 and rel[1]>.30)) else r.uniform(.30,.48)),flow=f_side,off=(.02,.06),lift=.3,mess=.08,stiff=.3,g=.2,w=.16,hug=1),
    'bangs':dict(n=330,part=1,seg=9,len=lambda q,rel,r:((1.20*r.uniform(.80,1.06)*np.clip((rel[1]+.0)/1.0,.50,1.2)) if (rel[2]>-.72 and abs(q[0])<.74 and rel[1]>.4) else ((1.55 if (rel[2]>-.62 and rel[1]>.1) else 3.2)+.45*rel[1])*r.uniform(.92,1.06)),flow=lambda q,rel,n,t,r:(np.array([q[0]*.35,-.6,1.0]) if (rel[2]>-.75 and abs(q[0])<.78 and rel[1]>-.2) else f_down(q,rel,n,t,r)+(np.array([np.sign(q[0])*.45,-.3,-.75]) if rel[2]>-.62 else 0)),off=(.03,.13),lift=.3,mess=.05,stiff=.4,g=.45,w=.165,nape=-.80,vol=lambda q,E:.035),
    }
