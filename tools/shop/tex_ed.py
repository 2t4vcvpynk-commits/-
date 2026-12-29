# old-town materials: setts (cobb), rubble masonry (rubb), dressed blocks (ashl), slates (slat); height field -> colour, normal. Tiles wrap.
import numpy as np,json
from PIL import Image
from scipy import ndimage as ni
N=1024
def fn(seed,*sg):   # wrapped noise of several sizes
    r=np.random.default_rng(seed).normal(size=(N,N));o=0
    for s,w in sg:q=ni.gaussian_filter(r,s,mode='wrap');o=o+w*q/q.std()
    return o
def rows(seed,nr,wmin,wmax,jr=.0,hv=0,off=1):
    """irregular courses; returns id map (warped), number of stones"""
    R=np.random.default_rng(seed);h=R.uniform(1-hv,1+hv,nr);ys=np.r_[0,np.cumsum(h)/h.sum()]*N;L=[]
    for i in range(nr):
        n=int(round(N/R.uniform(wmin,wmax)));n=max(3,n);w=R.uniform(1-jr,1+jr,n);xs=np.r_[0,np.cumsum(w)/w.sum()]*N+(R.uniform(0,N) if off else (i%2)*N/n/2);L.append((ys[i],ys[i+1],xs))
    return L
def build(L,seed,gap,rnd,warp,warpS):
    """signed distance inside each stone, rounded corners, edges warped by noise"""
    yy,xx=np.mgrid[0:N,0:N].astype('f4');wx=fn(seed+1,(warpS,1.))*warp;wy=fn(seed+2,(warpS,1.))*warp;X=(xx+wx)%N;Y=(yy+wy)%N;D=np.full((N,N),-9.,'f4');I=np.zeros((N,N),int);U=np.zeros((N,N),'f4');V=np.zeros((N,N),'f4');k=0
    for y0,y1,xs in L:
        m=(Y>=y0)&(Y<y1)
        for a,b in zip(xs[:-1],xs[1:]):
            k+=1;cx,cy=(a+b)/2,(y0+y1)/2;hw,hh=(b-a)/2-gap,(y1-y0)/2-gap;dx=(X-cx+N/2)%N-N/2;r=min(rnd,hh*.9,hw*.9);q=m&(np.abs(dx)<=(b-a)/2);
            dX=dx[q];dY=(Y[q]-cy);qx=np.abs(dX)-hw+r;qy=np.abs(dY)-hh+r;d=-(np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r);D[q]=d;I[q]=k;U[q]=dX/hw;V[q]=dY/hh
    return D,I,U,V,k
def nrm(h,k):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2*k;gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2*k;n=np.dstack([-gx,gy,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True);return n
def out(n,a,h,k):
    a=np.clip(a,0,1);Image.fromarray(np.uint8(a*255+.5)).save(f'tx/{n}_d.png');Image.fromarray(np.uint8((nrm(h,k)*.5+.5)*255+.5)).save(f'tx/{n}_n.png');G=json.load(open('tx/gain.json'));G[n]=[float(v) for v in(a**2.2).mean((0,1))];json.dump(G,open('tx/gain.json','w'));print(n,G[n])
def ao(h,s,k):return np.clip(1-(ni.gaussian_filter(h,s,mode='wrap')-h)*k,.25,1.15)
def pal(I,k,seed,C,jit):
    R=np.random.default_rng(seed);C=np.array([[c>>16&255,c>>8&255,c&255] for c in C])/255.;P=C[R.integers(0,len(C),k+1)]*R.uniform(1-jit,1+jit,(k+1,1))*R.uniform(1-jit*.14,1+jit*.14,(k+1,3));return P[I]
T=lambda R,k,I:R.random(k+1)[I]
# ---- setts, 2.4 m
L=rows(5,20,80,112,.16,.06);D,I,U,V,k=build(L,11,3.2,17,2.6,9);R=np.random.default_rng(3);s=np.clip(D/15,0,1);dome=np.sqrt(np.clip(1-(1-s)**2,0,1))
tilt=(R.normal(size=k+1)[I]*U+R.normal(size=k+1)[I]*V)*.10;f1=fn(21,(2.2,.5),(6,.8));f2=fn(22,(1,1.));h=dome*(1+.12*T(R,k,I))+(tilt+f1*.035+f2*.018)*s-.10*(D<0);joint=D<1.5
c=pal(I,k,7,(0x5a6067,0x646a70,0x4e555d,0x6d6f70,0x585c5e,0x70685f,0x474e57),.13);c=c*(1+f1[...,None]*.05+f2[...,None]*.055);c*=(1-.18*np.clip(fn(23,(16,1.)),0,2))[...,None]
g=np.array([.165,.160,.140])*(1+.22*f2[...,None]);moss=np.clip(fn(24,(34,1.))-.35,0,1)[...,None];g=g*(1-moss)+np.array([.150,.185,.090])*(1+.3*f2[...,None])*moss;e=np.clip((D+1)/5,0,1)[...,None];c=g*(1-e)+c*e;c=c*ao(h,7,.9)[...,None];out('cobb',c,h,9)
# ---- rubble, 2.8 m
L=rows(8,13,92,190,.42,.34);
D,I,U,V,k=build(L,31,4.5,16,5.2,15);R=np.random.default_rng(9);s=np.clip(D/11,0,1);dome=np.sqrt(np.clip(1-(1-s)**2,0,1));f1=fn(41,(3,.5),(9,1.));f2=fn(42,(1.1,1.));f3=fn(43,(22,1.))
h=dome*(.8+.55*T(R,k,I))+((R.normal(size=k+1)[I]*U+R.normal(size=k+1)[I]*V)*.16+f1*.10+f2*.03)*s;c=pal(I,k,17,(0x8a8478,0x777672,0x9a9080,0x6a6a68,0x83796a,0x5e6064,0xa0947e,0x73695c),.13);c=c*(1+f1[...,None]*.055+f2[...,None]*.05)
st=np.clip(fn(44,(40,1.)),0,2)[...,None];c*=1-.20*st;m=np.array([.42,.40,.355])*(1+.10*f2[...,None]+.05*f3[...,None]);e=np.clip((D+.5)/4.5,0,1)[...,None];c=m*(1-e)+c*e;c*=ao(h,8,.55)[...,None];lic=np.clip(fn(45,(5,1.),(20,.9))-2.1,0,1)[...,None];c=c*(1-lic*.5)+np.array([.60,.60,.48])*lic*.5;out('rubb',c,h,6.5)
# ---- ashlar, 2.4 m, 8 courses
L=rows(12,8,230,330,.22,.10);D,I,U,V,k=build(L,51,1.8,5,1.1,20);R=np.random.default_rng(14);s=np.clip(D/5,0,1);f1=fn(61,(4,.5),(14,1.));f2=fn(62,(1.,1.));chip=np.clip(fn(63,(4,1.))-1.5,0,1.5)*np.clip(1-D/26,0,1);bed=fn(64,(1,1.));bed=ni.gaussian_filter1d(bed,9,axis=1,mode='wrap');bed/=bed.std()
h=s*(.75+.25*T(R,k,I))+(f1*.045+f2*.03+bed*.035)*s-chip*.55;c=pal(I,k,27,(0x9a948a,0x8d8a84,0xa59c8c,0x84817b,0x978b7a,0x7a7a78),.075);c=c*(1+f1[...,None]*.05+f2[...,None]*.035+bed[...,None]*.025);dr=fn(65,(3,1.));dr=ni.gaussian_filter1d(dr,60,axis=0,mode='wrap');dr=np.clip(dr/dr.std(),0,2)[...,None];c*=1-.13*dr
e=np.clip((D+.5)/2.5,0,1)[...,None];c=np.array([.30,.285,.26])*(1-e)+c*e;c*=ao(h,6,.6)[...,None];out('ashl',c,h,5)
# ---- slates, 2.0 m, 11 rows, lower edges lie on the row beneath (v grows upwards = towards the ridge)
nr=11;yy,xx=np.mgrid[0:N,0:N].astype('f4');yy=N-1-yy;R=np.random.default_rng(19);w1=fn(71,(7,1.));r_=np.floor(yy/N*nr).astype(int);fr=yy/N*nr-r_;nc=9;X=(xx+w1*1.1)/N*nc+(r_%2)*.5+R.uniform(-.09,.09,nr)[r_];ci=np.floor(X).astype(int);fx=X-ci;idx=(r_*nc+ci%nc);drop=R.uniform(-.05,.03,nr*nc)[idx];q=fr-.055-drop*.6-(.018*fn(72,(5,1.)));low=q<0
gapx=np.minimum(fx,1-fx)*N/nc;f2=fn(73,(1,1.));f1=fn(74,(3,.6),(10,1.));H=np.clip(1-q,0,1)*.9+R.uniform(0,.25,nr*nc)[idx]+(fx-.5)*R.normal(size=nr*nc)[idx]*.18+f1*.04+f2*.025;H=np.where(low,-.15+.0*H,H)-.8*np.clip(1-gapx/3.0,0,1)
c=pal(idx,nr*nc,37,(0x4a5058,0x555a60,0x40464e,0x5c5a5c,0x4c4a50,0x596066),.12);c=c*(1+f1[...,None]*.05+f2[...,None]*.045);c*=np.clip(.30+gapx/7,.3,1)[...,None];c*=np.where(low,.38,1)[...,None];mo=np.clip(fn(75,(8,1.),(30,1.1))-2.0,0,1)[...,None];c=c*(1-mo*.6)+np.array([.27,.29,.19])*mo*.6;c*=(1-.25*np.clip(fr-.75,0,.25)*4*.5)[...,None];out('slat',c,H,6)
im=Image.new('RGB',(2048,1024))
for i,n in enumerate(('cobb','rubb','ashl','slat')):
    for j,s in enumerate('dn'):im.paste(Image.open(f'tx/{n}_{s}.png').resize((512,512)),(i*512,j*512))
im.save('ren/tex.png')
