# sidewalk of 200 x 100 mm interlocking blocks (2.4 m per repeat): colour, normal, roughness
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
O='/home/user/-/public/onope/tex/';N=2048;r=np.random.default_rng(7)
nz=lambda s,seed:(lambda a:(a-a.mean())/a.std())(G(np.random.default_rng(seed).normal(size=(N,N)),s,mode='wrap'))
px=N/2.4;y,x=np.mgrid[0:N,0:N]/px   # metres
# herringbone at 45 deg would not tile simply: stretcher bond, rows of 0.1 m, blocks 0.2 m, half offset
wob=.0012*nz(60,1);yy=y+wob;xx=x+.0012*nz(60,2)
row=np.floor(yy/.1).astype(int)%24;fx=xx/.2+.5*(row%2);col=np.floor(fx).astype(int)%12;id_=row*12+col
u=(fx%1)*.2;v=(yy/.1%1)*.1;d=np.minimum(np.minimum(u,.2-u),np.minimum(v,.1-v))   # distance to the joint
cr=np.minimum(np.hypot(np.minimum(u,.2-u)-.008,np.minimum(v,.1-v)-.008),9);d=np.where((np.minimum(u,.2-u)<.008)&(np.minimum(v,.1-v)<.008),.008-cr,d)
jt=1/(1+np.exp((d-.0028)/.0006));bev=np.clip((d-.0025)/.006,0,1);bev=np.sin(bev*np.pi/2)
kind=r.choice(3,288,p=[.62,.26,.12]);C=np.array([[.62,.61,.59],[.53,.525,.515],[.64,.605,.55]])[kind]*(1+r.normal(size=(288,1))*.055);c=C[id_]
g=nz(.8,3);g2=nz(2.2,4);c=c*(1+.075*g+.05*g2)[...,None];st=(nz(1.1,5)>2.1)*1.;c=c*(1-.28*G(st,.7))[...,None];lt=(nz(1.0,6)>2.2)*1.;c=c+.16*G(lt,.6)[...,None]
c*=(1-.16*(1-bev))[...,None]
dirt=np.clip(.5+.5*nz(90,8),0,1)*.16+np.clip(nz(24,9)-.8,0,2)*.05;c*=(1-dirt)[...,None]
jc=np.array([.27,.26,.24])*(1+.18*nz(1.5,10))[...,None];moss=np.clip(nz(70,11)-1.0,0,1)[...,None];jc=jc*(1-moss)+np.array([.17,.21,.11])*moss
c=c*(1-jt[...,None])+jc*jt[...,None]
for i in range(11):   # old chewing gum
    a,b=r.uniform(0,2.4,2);R=r.uniform(.009,.017);q=np.hypot((x-a+1.2)%2.4-1.2,((y-b+1.2)%2.4-1.2)*r.uniform(.8,1.2));m=1/(1+np.exp((q-R)/.0012));c=c*(1-m[...,None]*.30)
h=bev*1.0-jt*.7+.05*g2+.03*g;tilt=r.normal(size=(288,2))*.05;h=h+tilt[id_][...,0]*(u-.1)/.1+tilt[id_][...,1]*(v-.05)/.05
h=G(h,.8,mode='wrap')*.0032*px;gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2;gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2;n=np.dstack([-gx,gy,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True)
sv=lambda a,f,s,q:Image.fromarray(np.uint8(np.clip(a,0,1)*255+.5)).resize((s,s),Image.LANCZOS).save(O+f,quality=q)
sv(c,'sidewalk_d.jpg',1024,86);sv(n*.5+.5,'sidewalk_n.jpg',1024,86);sv(np.repeat((.82+.12*jt+.04*g)[...,None],3,2),'sidewalk_r.jpg',512,80)
# road paint: worn by tyres, cracked, thin film of dust; two strips side by side in one picture (u = across the bar, v = along)
W,H=256,1024;f=lambda s,k:(lambda a:(a-a.mean())/a.std())(G(np.random.default_rng(k).normal(size=(H,W)),s,mode='wrap'))
yy,xx=np.mgrid[0:H,0:W];e=np.minimum(xx,W-1-xx)/W;ee=np.minimum(yy,H-1-yy)/H*4
w=.55*f((3,3),1)+.55*f((9,5),2)+.8*f((60,30),3)+.35*f((1,1),4);w+=np.clip(.05-e,0,1)*26*(.6+.4*f((6,2),5))+np.clip(.05-ee,0,1)*22
tr=np.exp(-((yy/H-.33)/.10)**2)+np.exp(-((yy/H-.70)/.10)**2);w+=.75*tr
m=1/(1+np.exp(-(w-1.75)/.16));cr=np.abs(f((14,14),6))<.020;cr2=np.abs(f((22,18),9))<.012;m=np.maximum(m,G((cr2)*1.,.6)*.35)
p=np.array([.80,.80,.77])*(1+.035*f((1,1),7)-.05*np.clip(f((40,30),8),-1,2)-.10*tr)[...,None];a=np.array([.225,.225,.23])*(1+.22*f((.8,.8),10))[...,None]
c=p*(1-m[...,None]*.92)+a*m[...,None]*.92;Image.fromarray(np.uint8(np.clip(c,0,1)*255)).save(O+'zebra_d.jpg',quality=84)
