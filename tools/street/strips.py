# strips.jpg: 4 columns that repeat upwards: guiding bars, warning dots (0.3 m tiles, 4 in a column), white road line (2.4 m), a more worn one
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
O='/home/user/-/public/onope/tex/';W,H=256,1024;Z=2;w,h=W*Z,H*Z
def nz(s,k):
    a=G(np.random.default_rng(k).normal(size=(h,w)),np.multiply(s,Z),mode='wrap');return(a-a.mean())/a.std()
yy,xx=np.mgrid[0:h,0:w]/(w/.3)   # metres over 0.3 m
u,v=xx%.3,yy%.3;cols=[]
def tac(H_,k):
    hh=G(H_,1.2,mode='wrap');gy,gx=np.gradient(hh);sh=1-2.6*gx-3.2*gy;j=np.minimum(np.minimum(u,.3-u),np.minimum(v,.3-v));jt=1/(1+np.exp((j-.0016)/.0005));ao=1-.34*np.clip(G(H_,9,mode='wrap')-H_,0,1)
    t=np.floor(yy/.3).astype(int)%4;tv=np.array([1,.94,1.03,.97])[t]
    c=np.array([.80,.585,.13])*(sh*ao*tv*(1+.04*nz(1,k)+.05*nz(14,k+1)))[...,None]
    top=np.clip(H_,0,1);wr=1/(1+np.exp(-(nz(2.4,k+2)+.7*nz(12,k+3)-1.5)/.2))*top;c=c*(1-.45*wr[...,None])+np.array([.52,.47,.36])*.45*wr[...,None]
    d=np.clip(.45+.4*nz(40,k+4),0,1)*.20*(1.25-top);c=c*(1-d[...,None])+np.array([.20,.18,.15])*d[...,None];return c*(1-.68*jt[...,None])
sm=lambda d,r,e=.0016:1/(1+np.exp((d-r)/e))
H1=np.zeros((h,w))
for i in range(4):cx=.0375+i*.075;H1=np.maximum(H1,sm(np.hypot(np.maximum(np.abs(v-.15)-.125,0),u-cx),.0125))
H2=np.zeros((h,w))
for i in range(5):
    for j in range(5):H2=np.maximum(H2,sm(np.hypot(u-.03-i*.06,v-.03-j*.06),.0135))
cols+=[tac(H1,10),tac(H2,20)]
def line(k,th):
    e=np.minimum(xx,.3-xx)/.3;s=.5*nz(1.2,k)+.6*nz((9,4),k+1)+.75*nz((60,24),k+2)+.35*nz(.7,k+3)+np.clip(.07-e,0,1)*(20+6*nz((5,1),k+4));m=1/(1+np.exp(-(s-th)/.16));cr=(np.abs(nz((10,26),k+5))<.012)*.5;m=np.maximum(m,G(cr,.8))
    p=np.array([.82,.82,.79])*(1+.03*nz(1,k+6)-.06*np.clip(nz(50,k+7),-1,2))[...,None];a=np.array([.215,.215,.22])*(1+.2*nz(.8,k+8))[...,None];return p*(1-m[...,None])+a*m[...,None]
cols+=[line(40,2.1),line(60,1.35)]
Image.fromarray(np.uint8(np.clip(np.concatenate(cols,1),0,1)*255+.5)).resize((W*4,H),Image.LANCZOS).save(O+'strips_d.jpg',quality=86)
