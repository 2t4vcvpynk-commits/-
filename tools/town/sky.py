# a panorama of cumulus: R = how much cloud, G = how lit (ray-marched through 3-D noise)
import numpy as np;from scipy.ndimage import map_coordinates as mc,gaussian_filter;from PIL import Image
rng=np.random.default_rng(11);O='/home/user/-/public/onope/town/';N=96;V=gaussian_filter(rng.random((N,N,N)),.6,mode='wrap');V=(V-V.min())/(V.max()-V.min())
def n3(p):return mc(V,[p[...,i]%N for i in range(3)],order=1,mode='grid-wrap')
def fbm(p,o):
    s=0;a=.5;q=p*1.
    for i in range(o):s=s+a*n3(q);q=q*2.07+13.1;a*=.5
    return s/(1-.5**o)
W,H=1536,384;az=(np.arange(W)+.5)/W*2*np.pi-np.pi;el=(np.arange(H)[::-1]+.5)/H*np.pi/2;A,E=np.meshgrid(az,el);d=np.stack([np.cos(E)*np.cos(A),np.sin(E),np.cos(E)*np.sin(A)],-1)
B0,B1=1.0,1.75
def dens(p,o=5):
    h=np.clip((p[...,1]-B0)/(B1-B0),0,1);base=fbm(np.stack([p[...,0]*2.6,p[...,2]*2.6,p[...,1]*.6+3],-1),2);det=fbm(p*9.,o-1);return np.clip((base*1.0+det*.42-.72-.30*h**1.5-.25*np.clip(.12-h,0,1)/.12),0,1)*34
T=np.ones((H,W));L=np.zeros((H,W));y=np.maximum(d[...,1],.035);t0=B0/y;t1=np.minimum(B1/y,B0/y+3.5);n=44;dt=(t1-t0)/n;s=np.array([.45,.8,.4]);s/=np.linalg.norm(s)
for i in range(n):
    p=d*(t0+(i+.5)*dt)[...,None];r=dens(p)*np.exp(-np.maximum(t0-9,0)*.12);m=r>1e-3
    if not m.any():continue
    q=p[m];od=sum(dens(q+s*k,3)*w for k,w in((.05,.06),(.13,.1),(.28,.17)));li=np.exp(-od*.55)*.8+.2*np.exp(-od*.12);hh=np.clip((q[...,1]-B0)/(B1-B0),0,1);li=li*(.72+.28*hh)
    a=1-np.exp(-r[m]*np.minimum(dt[m],.08)*1.6);L[m]+=T[m]*a*li;T[m]*=1-a
R=1-T;G=np.where(R>.004,L/np.maximum(R,.004),.7);G=gaussian_filter(G,.6);R*=np.clip((E-.02)/.08,0,1);print(R.mean(),G[R>.5].mean(),np.percentile(G[R>.5],[5,50,95]))
Image.fromarray((np.stack([R,np.clip(G,0,1),R*0],-1)*255).astype('u1')).save(O+'clouds.webp',quality=88,method=6)
# grass and clipped-hedge pictures (tile seamlessly)
from PIL import ImageDraw,ImageFilter
import random;random.seed(4)
def tile(n,bg,fn,cnt,blur=0):
    S=1024;im=Image.new('RGB',(S,S),bg);D=ImageDraw.Draw(im)
    for i in range(cnt):fn(D,S,i/cnt)
    if blur:im=im.filter(ImageFilter.GaussianBlur(blur))
    im=im.resize((512,512),Image.LANCZOS);im.save(O+n+'.webp',quality=80,method=6)
def blade(D,S,q):
    x,y=random.random()*S,random.random()*S;a=random.gauss(0,1.2);l=random.uniform(14,34);g=random.uniform(.55,1.1)*(.55+.45*q);c=tuple(int(v*g) for v in random.choice([(92,112,54),(78,104,48),(110,122,66),(128,124,78),(70,92,44)]))
    for ox in(-S,0,S):
        for oy in(-S,0,S):
            if -40<x+ox<S+40 and -40<y+oy<S+40:D.line((x+ox,y+oy,x+ox+np.sin(a)*l,y+oy-np.cos(a)*l*.8),fill=c,width=random.choice([2,3]))
tile('grass',(46,54,28),blade,42000)
def leaf(D,S,q):
    x,y=random.random()*S,random.random()*S;a=random.random()*6.28;l=random.uniform(13,24);w=l*.42;g=random.uniform(.5,1.1)*(.35+.65*q);c=tuple(int(v*g) for v in random.choice([(74,104,48),(62,92,42),(92,118,58),(52,80,38)]));u=(np.cos(a)*l,np.sin(a)*l);v=(-np.sin(a)*w,np.cos(a)*w)
    for ox in(-S,0,S):
        for oy in(-S,0,S):
            X,Y=x+ox,y+oy
            if -40<X<S+40 and -40<Y<S+40:D.polygon([(X-u[0],Y-u[1]),(X+v[0],Y+v[1]),(X+u[0],Y+u[1]),(X-v[0],Y-v[1])],fill=c);D.line((X-u[0],Y-u[1],X+u[0],Y+u[1]),fill=tuple(min(255,int(k*1.25)) for k in c))
tile('hedge',(18,26,14),leaf,16000)
