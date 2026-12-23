# paints the skin of one head in its own unwrap from 3D positions: tone, blood, pores, lips, brows, lid line, stubble, age
from head import *;from PIL import Image,ImageDraw,ImageFilter;from scipy import ndimage as nd
UP=[467,7223,7220,7217,7212,11953,7207,7173,7172];LO=[495,7244,7239,7233,7165,7202]
def ns(P,f,seed,o=3):
    """cheap 3D value noise on positions"""
    r=np.random.RandomState(seed);T=r.rand(32,32,32).astype(np.float32);s=0;a=1;t=0
    for k in range(o):
        q=P*f*2**k+seed*3.1+k*7.7;s=s+a*nd.map_coordinates(T,[q[...,i]%32 for i in range(3)],order=1,mode='grid-wrap');t+=a;a*=.5
    return s/t*2-1
def sm(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def lin(c):c=np.array([(c>>16)&255,(c>>8)&255,c&255])/255.;return np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4)
def srgb(l):l=np.clip(l,0,1);return np.where(l<.0031308,l*12.92,1.055*l**(1/2.4)-.055)
class Head:
    def __init__(s,T,W=1024):
        s.T=T;V=s.V=shape(T);s.W=W;fi=region(V)
        e=[j for i,g in enumerate(G) if g=='helper-l-eye' for j in F[i]];q=V[e];s.E=(q.min(0)+q.max(0))/2;s.er=((q.max(0)-q.min(0))/2).max()
        # keep the outside only: no mouth bag, no socket behind the eyeball
        E2=s.E*[-1,1,1];keep=[]
        for i in fi:
            c=V[F[i]].mean(0);u=UV[FU[i]].mean(0)
            if u[1]<.15 and .74<u[0]<.94:continue
            k=0
            for ee in(s.E,E2):
                d=c-ee
                if np.linalg.norm(d*[1,1,1])<s.er*1.25 and d[2]<s.er*.35 and abs(d[0])<s.er*1.1:k=1
            if not k:keep.append(i)
        s.fi=keep;vs=s.vs=sorted({j for i in keep for j in F[i]});ix=s.ix={v:k for k,v in enumerate(vs)};s.P=V[vs]
        s.tri=np.array([(ix[f[0]],ix[f[a]],ix[f[a+1]]) for f in (F[i] for i in keep) for a in range(1,len(f)-1)])
        s.c=(5.75+(V[362][1]-shape({})[362][1])*0,.35);s.uv=unwrap(s.P,s.E[1]-.1,.35)
        p=s.P;n=np.zeros_like(p);t=s.tri;fn=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]])
        for k in range(3):np.add.at(n,t[:,k],fn)
        s.N=n/np.linalg.norm(n,axis=1,keepdims=True)
    def maps(s):
        Wd=s.W;uv=s.uv*Wd;uv=np.stack([uv[:,0],Wd-uv[:,1]],1);out=np.zeros((Wd,Wd,6),np.float32);zb=np.full((Wd,Wd),-1e9,np.float32);A=np.concatenate([s.P,s.N],1);R=np.hypot(s.P[:,0],s.P[:,2]-.35)
        for a,b,c in s.tri:
            P0,B,C=uv[a],uv[b],uv[c];x0=max(int(min(P0[0],B[0],C[0])-1),0);x1=min(int(max(P0[0],B[0],C[0])+2),Wd);y0=max(int(min(P0[1],B[1],C[1])-1),0);y1=min(int(max(P0[1],B[1],C[1])+2),Wd)
            if x1<=x0 or y1<=y0 or x1-x0>Wd*.5:continue
            X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5);d=(B[0]-P0[0])*(C[1]-P0[1])-(C[0]-P0[0])*(B[1]-P0[1])
            if abs(d)<1e-9:continue
            w1=((X-P0[0])*(C[1]-P0[1])-(C[0]-P0[0])*(Y-P0[1]))/d;w2=((B[0]-P0[0])*(Y-P0[1])-(X-P0[0])*(B[1]-P0[1]))/d;w0=1-w1-w2;r=w0*R[a]+w1*R[b]+w2*R[c];k=(w0>=-.02)&(w1>=-.02)&(w2>=-.02)&(r>zb[y0:y1,x0:x1])
            if k.any():out[y0:y1,x0:x1][k]=w0[k][:,None]*A[a]+w1[k][:,None]*A[b]+w2[k][:,None]*A[c];zb[y0:y1,x0:x1][k]=r[k]
        h=zb>-1e8;ii=nd.distance_transform_edt(~h,return_distances=False,return_indices=True);return out[tuple(ii)]
    def curve(s,ids,x):
        q=s.V[ids];o=np.argsort(np.abs(q[:,0]));xs=np.abs(q[o,0]);return np.interp(np.abs(x),xs,q[o,1],right=np.nan)
    def paint(s,skin=0xe9bd9c,lip=0xb5625a,lipk=.75,brow=0x2a1c16,browk=1,browth=1,blush=.0,stub=0,age=0,seed=1,fem=0,liner=0,shadow=0,prev=None):
        M=s.maps();P=M[...,:3];N=M[...,3:];x,y,z=P[...,0],P[...,1],P[...,2];ax=np.abs(x);E=s.E;V=s.V;W=s.W
        c=np.ones(P.shape)*lin(skin);red=np.zeros(x.shape)
        g=lambda cx,cy,cz,r:np.exp(-((ax-cx)**2+(y-cy)**2+(z-cz)**2)/(r*r))
        nose=V[5134] if 0 else V[297];mouth=V[520]
        # blood under the skin: cheeks, nose tip, ears, chin, lids; yellow forehead; darker round the jaw
        red+=.55*g(.42,(E[1]+mouth[1])/2,E[2]-.05,.22)+.5*g(0,nose[1]+.06,nose[2],.13)+.35*g(.62 if 0 else .75,E[1]-.2,.2,.28)+.25*g(0,mouth[1]-.38,1.2,.18)+.35*g(E[0],E[1]-.13,E[2]+.1,.13)
        red+=.16*ns(P,3.2,seed)+.10*ns(P,9,seed+1);red+=blush*g(.44,(E[1]+mouth[1])/2+.06,E[2]-.02,.20)*1.1
        c=c*(1+red[...,None]*np.array([.06,-.13,-.12]));c*=1+(.035*ns(P,1.6,seed+2)+.028*ns(P,7,seed+3)+.03*ns(P,34,seed+4,2)+.022*ns(P,90,seed+5,1))[...,None]
        c*=1-(.10*sm(-.1,-.7,N[...,1])*sm(5.2,4.7,y))[...,None]
        # tired skin under the eyes, brown spots, age
        bag=np.exp(-((ax-E[0])/.15)**2-((y-(E[1]-.155))/.05)**2)*(z>E[2]-.2);lid=np.exp(-((ax-E[0])/.17)**2-((y-(E[1]+.075))/.05)**2)*(z>E[2]-.2);c*=1-(lid*(.13+shadow))[...,None]*np.array([.6,1,1])
        c*=1-bag[...,None]*np.array([.06,.10,.08])*(1+age*1.4-.5*fem)
        r=np.random.RandomState(seed);H=np.zeros(x.shape)
        for k in range(int(5+age*34)):
            i=r.randint(len(s.P));p=s.P[i];d=np.linalg.norm(P-p,axis=-1);q=r.uniform(.006,.012+.03*age*r.rand());c*=1-(np.exp(-(d/q)**2)*r.uniform(.12,.38))[...,None]*np.array([.7,1,1.1])
        if age>.2:
            yf=E[1]+.42
            for k in range(4):
                w=np.exp(-((y-(yf+k*.105+.02*np.sin(ax*5+k)+.012*ns(P,5,k+20,1)))/.007)**2)*sm(.52,.3,ax)*(z>.5);c*=1-(w*.20*age)[...,None];H-=w*.8*age
            for k in range(3):
                a=(-.5+k*.45);dx=(ax-E[0]-.17);dy=(y-E[1]);l=dx*np.sin(a)-dy*np.cos(a);t=dx*np.cos(a)+dy*np.sin(a);w=np.exp(-(l/.006)**2)*sm(0,.03,t)*sm(.16,.08,t);c*=1-(w*.22*age)[...,None];H-=w*.6*age
        # lips
        up=s.curve(UP,x);lo=s.curve(LO,x);hw=max(abs(V[UP[-1]][0]),abs(V[LO[-1]][0]));cy=V[474][1];wob=.004*ns(P,14,seed+9,2)
        cor=np.sqrt(np.clip(1-(ax/(hw*1.0))**2.6,0,1));upc=np.nan_to_num(up,nan=-9);loc=np.nan_to_num(lo,nan=99)
        mc=(cy+V[LO[-1]][1])/2;tp=sm(hw*1.12,hw*.62,ax);upc=mc+(np.where(np.isnan(up),V[UP[-1]][1],up)-mc)*tp;loc=mc+(np.where(np.isnan(lo),V[LO[-1]][1],lo)-mc)*tp
        f=np.minimum(upc+wob-y,y-loc+wob);L=sm(-.006,.012,f)*(z>.95)*sm(hw*1.12,hw*1.0,ax)
        crease=np.abs(np.sin(x*95+2.2*ns(P,8,seed+7,2)));lc=lin(lip)*(1-.16*(1-crease[...,None])**2+.10*ns(P,25,seed+8,2)[...,None]);inner=np.exp(-((y-V[520][1])/.030)**2)
        c=c*(1-(L*lipk)[...,None])+(lc*(1-.45*inner[...,None]))*(L*lipk)[...,None];H+=-.5*L*(1-crease)**2;s.Lm=L
        # the dark line where the lashes stand, fold over the lid
        # brows: single hairs combed outwards
        im=Image.new('L',(W*2,W*2),0);d=ImageDraw.Draw(im);tree=None
        yb=lambda t:E[1]+(.182 if fem else .170)+(.030 if fem else .024)*np.sin(np.pi*min(1,t*.95))-(.014 if fem else .020)*t*t
        from scipy.spatial import cKDTree
        fr=(z>.6);Q=P[fr];ij=np.argwhere(fr);tr=cKDTree(Q[:,:2])
        nh=int((520 if fem else 820)*browth)
        for sg in(-1,1):
            for k in range(nh):
                t=r.rand()**.9;xx=E[0]-.165+t*(.345 if fem else .36);th=(.026 if fem else .036)*browth**.5*(np.sin(np.pi*min(1,.18+t*.75))**.8)*(1-.55*t)*(.6+.4*sm(0,.12,t));yy=yb(t)+r.uniform(-1,1)*th;a=(1.15*(1-t)**1.6 if t<.45 else -.12-.25*t)+r.normal(0,.13)-(.55 if yy>yb(t) and t>.25 else 0);l=r.uniform(.045,.078)
                x2,y2=xx+np.cos(a)*l,yy+np.sin(a)*l;m=(xx*.5+x2*.5,yy*.5+y2*.5+.004)
                _,ii=tr.query([(sg*xx,yy),(sg*m[0],m[1]),(sg*x2,y2)]);pts=[(ij[i][1]*2+1,ij[i][0]*2+1) for i in ii];d.line(pts[:2],fill=int(r.uniform(110,200)*(.35+.65*sm(0,.16,t))),width=2);d.line(pts[1:],fill=int(r.uniform(70,140)*(.35+.65*sm(0,.16,t))),width=1)
        br=np.asarray(im.resize((W,W),Image.LANCZOS)).astype(float)/255;br=np.clip(br*1.15+.55*nd.gaussian_filter(br,3.2),0,1)*browk;c=c*(1-br[...,None]*.88)+lin(brow)*br[...,None]*.88;s.br=br
        from hair import hairline
        th=np.arctan2(x,z-.12);hl=hairline(th,E)+.035*ns(P,9,seed+40,2)+.05*ns(P,40,seed+41,1);sc=sm(-.02,.10,y-hl)*sm(E[1]-1.25,E[1]-1.0,y)*np.where((ax>.80)&(y<E[1]+.30)&(np.abs(th)>1.12)&(np.abs(th)<1.85),0,1)
        s.scalp=np.clip(nd.gaussian_filter(sc,1.2),0,1)*(.86+.14*ns(P,60,seed+42,1));c0=c
        if prev is not None:c=c*(1-s.scalp[...,None])+lin(prev)*.7*s.scalp[...,None]
        if stub:
            bd=sm(-.02,.12,(V[297][1]-.05)-y)*sm(.0,.35,z)*sm(-.62,.25,N[...,1]+.55*(z-.55))*sm(V[724][1]-.16,V[724][1]+.10,y)*sm(1.0,.72,ax)*(1-L)*(1-.8*g(0,V[297][1]-.12,1.4,.05));bd*=np.clip(1-sm(.12,.34,(y-(V[520][1]-.02))/.6+0*ax)*sm(.25,.5,ax),0,1);sp=.72+.55*r.rand(W,W)**3*sm(-.6,.3,ns(P,7,seed+31))
            c*=1-(bd*stub*sp*.34)[...,None]*np.array([1,.92,.80])
        # the edge of the eye's opening: a dark, slightly wet line, stronger above
        cn={}
        for t in s.tri:
            for a_,b_ in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):kk=(min(a_,b_),max(a_,b_));cn[kk]=cn.get(kk,0)+1
        ed=[kk for kk,v in cn.items() if v==1 and all(np.linalg.norm(s.P[j]*[np.sign(s.P[j][0]),1,1]-E)<s.er*1.5 for j in kk)]
        if ed:
            q=np.concatenate([s.P[[k_[0] for k_ in ed]]*(1-f_)+s.P[[k_[1] for k_ in ed]]*f_ for f_ in(0,.25,.5,.75)]);dd=np.full(x.shape,9.);nr=(np.abs(ax-E[0])<.4)&(np.abs(y-E[1])<.35)&(z>.4);dl,il=cKDTree(q).query(P[nr]);dd[nr]=dl;uy=np.zeros(x.shape);uy[nr]=sm(-.03,.03,q[il][:,1]-E[1]+.02)
            c*=1-(np.exp(-(dd/.020)**2)*(.30+.45*uy)*(.55+.45*min(1,liner+.3)))[...,None]*np.array([.85,1,1]);c*=1-(np.exp(-(dd/.055)**2)*uy*(.16+.18*liner))[...,None]*np.array([.7,1,1]);s.edge=q
        s.H=H;s.P3=P;s.c3=c;return (srgb(c)*255).astype('uint8')
