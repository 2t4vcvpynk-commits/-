# tiling surfaces of the izakaya: <name>_d (colour, normalised so its linear mean is known) and <name>_n
import numpy as np,json
from PIL import Image
rng=np.random.default_rng(11);T='/home/user/-/public/onope/tex/';G={}
def tn(n,cut,seed,ax=1,ay=1):
    r=np.random.default_rng(seed).normal(size=(n,n));f=np.fft.fft2(r);k=np.fft.fftfreq(n)*n;kx,ky=np.meshgrid(k,k);R=np.hypot(kx*ax,ky*ay)
    m=np.exp(-((R-cut)/(cut*.45+1))**2);o=np.real(np.fft.ifft2(f*m));return o/o.std()
def nrm(h,s,name):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s;l=np.sqrt(dx*dx+dy*dy+1);Image.fromarray(np.uint8(np.stack([-dx/l,dy/l,1/l],-1)*127.5+127.5)).save(f'tx/{name}_n.png')
def out(c,name):
    c=np.clip(c,0,255);Image.fromarray(np.uint8(c)).save(f'tx/{name}_d.png');l=((c/255.)**2.2).mean((0,1));G[name]=[float(v) for v in l]
def ld(f,n=1024):return np.asarray(Image.open(T+f+'_d.jpg').convert('RGB').resize((n,n),Image.LANCZOS)).astype(float)
def neutral(c,sat=.45,con=1.,mean=190):   # keep the pattern, loose most of the hue: the colour comes from the tint
    l=c.mean(-1,keepdims=True);c=l+(c-l)*sat;m=c.mean((0,1));return (c-m)*con+mean
# wood, straight grain along v; pores and old varnish
w=ld('ced');l=w.mean(-1);l=(l-l.mean())/l.std();n=1024
w=neutral(w,.35,1.35,178)+tn(n,5,1,1,3)[...,None]*4+tn(n,2,9)[...,None]*3-np.clip(tn(n,120,2,1,.06)-1.6,0,3)[...,None]*16;out(w,'wood');nrm(l*.5-np.clip(tn(n,120,2,1,.06)-1.6,0,3)*.5+tn(n,60,3)*.05,.45,'wood')
w=ld('oak');l=w.mean(-1);l=(l-l.mean())/l.std();w=neutral(w,.5,1.3,196)+tn(n,3,4,1,3)[...,None]*3;out(w,'hino');nrm(l*.35+tn(n,90,5,1,.1)*.12,.3,'hino')
# juraku plaster: sandy, with straw and the soft marks of the trowel
h=tn(n,170,1)*.6+tn(n,60,2)*.5+tn(n,9,3)*.5;c=np.full((n,n,3),196.)+(tn(n,170,1)*5+tn(n,14,4)*3.5+tn(n,3,5)*3.5)[...,None]*np.array([1,.97,.88])
yy,xx=np.mgrid[0:n,0:n]
for i in range(900):
    x,y=rng.integers(0,n,2);a=rng.uniform(0,np.pi);L=rng.integers(5,19);t=np.arange(L);xs=(x+np.cos(a)*t).astype(int)%n;ys=(y+np.sin(a)*t).astype(int)%n;c[ys,xs]+=rng.choice([-34,22]);h[ys,xs]+=1.2
out(c,'plas');nrm(h,.16,'plas')
def tiles(n,k,g,face,grout,var,name,rough,bev=5.,ns=1.,wear=0,off=0):
    t=n//k;y,x=np.mgrid[0:n,0:n];row=y//t;x2=(x+(row%2)*off*t).astype(int)%n;fx=x2%t;fy=y%t;d=np.minimum(np.minimum(fx,t-1-fx),np.minimum(fy,t-1-fy))+tn(n,60,31)*.5*rough**.3;m=np.clip((d-g)/2.,0,1)
    v=rng.uniform(-var,var,(k,k,1))+rng.uniform(-var*.25,var*.25,(k,k,3));v=v[row,x2//t];c=np.array(face,float)[None,None]+v+(tn(n,8,7)*rough*1.6+tn(n,45,8)*rough+tn(n,200,6)*rough*.8)[...,None]
    if wear:c+=(np.clip(tn(n,3,21),-2,2)*wear)[...,None]
    gr=np.array(grout,float)+(tn(n,60,5)*3+tn(n,4,15)*4)[...,None];out(c*m[...,None]+gr*(1-m[...,None]),name)
    nrm(np.clip((d-g)/bev,0,1)*1.3+(tn(n,30,9)*.04+tn(n,150,3)*.05)*rough*.5+tn(n,7,19)*.05,ns,name)
tiles(1024,4,3,(92,88,84),(58,55,52),9,'ston',4,4,.9,4,.5)      # 1.6 m, slate-look floor tile 40 cm, laid in running bond
tiles(1024,8,3,(128,66,46),(78,66,58),10,'qtil',3.4,6,1.,5)   # 1.2 m, quarry tile 15 cm
tiles(1024,8,2,(226,225,219),(168,163,152),3.5,'wtil',.5,7,.8,1.5) # .8 m, white glazed wall tile 10 cm
# brushed stainless: long fine scratches along u, faint wiping marks
s=tn(n,150,1,.03,1)*.7+tn(n,60,2,.05,1)*.4;c=200+(s*4+tn(n,4,3)*3+tn(n,14,8)*1.6)[...,None]*np.array([1,1,1.02]);out(c,'stel');nrm(s+tn(n,5,8)*.6,.05,'stel')
# tatami: rush over warp, .5 m
yy,xx=np.mgrid[0:n,0:n];rib=np.abs(np.sin(yy/n*np.pi*110));warp=np.cos(xx/n*2*np.pi*32);h=rib+.35*warp*np.sin(yy/n*np.pi*110)
c=np.array([186,176,122.])+(tn(n,200,1,.05,1)*9+tn(n,40,4,.1,1)*4+tn(n,3,2)*4+(rib-.6)*26+warp*4)[...,None]*np.array([1,1,.8]);out(c,'tata');nrm(h,.55,'tata')
# woven cloth .25 m
a=np.sin(xx/n*2*np.pi*128);b=np.sin(yy/n*2*np.pi*128);h=np.where(((xx*128//n)+(yy*128//n))%2==0,np.abs(a),np.abs(b));c=190+(h-.6)[...,None]*34+(tn(n,60,1)*5+tn(n,6,2)*4)[...,None];out(np.repeat(c,3,2) if c.shape[2]==1 else c,'clot');nrm(h+tn(n,8,3)*.2,.5,'clot')
# plain: paint, plastic, ceramics, enamel — never quite even
n=512;c=np.full((n,n,3),214.)+(tn(n,4,1)*2.4+tn(n,20,2)*1.4+tn(n,110,3)*1.2)[...,None];out(c,'flat');nrm(tn(n,60,4)*.6+tn(n,12,5),.035,'flat')
json.dump(G,open('tx/gain.json','w'));print({k:[round(x,2) for x in v] for k,v in G.items()})
