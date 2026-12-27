# tex/mf.jpg: muzzle flames (upper row seen along the barrel, lower row from the side) and gun smoke (luminance = density), 256 px cells, 4 x 3
import numpy as np
from PIL import Image
n=512
def noise(seed,cells,oc=5,g=.55):
    r=np.random.default_rng(seed);o=np.zeros((n,n));a=1;t=0
    for k in range(oc):
        c=cells*2**k
        if c>n//2:break
        q=r.random((c+3,c+3));x=np.arange(n)/n*c;i=x.astype(int);f=x-i;f=f*f*f*(f*(f*6-15)+10);A=q[i][:,i]*(1-f)+q[i][:,i+1]*f;B=q[i+1][:,i]*(1-f)+q[i+1][:,i+1]*f
        o+=(A*(1-f[:,None])+B*f[:,None])*a;t+=a;a*=g
    return o/t
def samp(a,x,y):
    x=np.clip((x+1)/2*(n-1.01),0,n-1.01);y=np.clip((y+1)/2*(n-1.01),0,n-1.01);i=x.astype(int);j=y.astype(int);f=x-i;g=y-j
    return (a[j,i]*(1-f)+a[j,i+1]*f)*(1-g)+(a[j+1,i]*(1-f)+a[j+1,i+1]*f)*g
Y,X=np.mgrid[-1:1:n*1j,-1:1:n*1j]
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def ramp(T): # heat to light: dull red, orange, straw, white
    r=np.clip(T*2.3,0,1)**1.05;g=np.clip(T*1.55-.10,0,1)**1.35;b=np.clip(T*1.35-.52,0,1)**1.6;return np.stack([r,g,b],-1)
def front(k):
    r=np.random.default_rng(k);w1=noise(k*7+1,3)-.5;w2=noise(k*7+2,3)-.5;x=X+w1*.62+(noise(k*7+3,10,3)-.5)*.20;y=Y+w2*.62+(noise(k*7+4,10,3)-.5)*.20
    a=np.arctan2(y,x);R=np.hypot(x,y);R0=np.hypot(X,Y);L=.34+0*a
    for i in range(r.integers(2,5)):
        c=r.uniform(-np.pi,np.pi);d=np.angle(np.exp(1j*(a-c)));L=L+r.uniform(.24,.60)*np.exp(-(d/r.uniform(.22,.55))**2)
    T=np.clip(1-R/L,0,1)**.8;f=noise(k*7+5,7,4,.62);T=T*(.45+1.1*f)*1.15+np.exp(-(R/.13)**2)*.55;T-=.16*ss(.45,.75,noise(k*7+6,5,4))*(1-np.exp(-(R/.16)**2))
    return ramp(np.clip(T,0,1.1)*ss(1.0,.72,R0))
def side(k): # out of the muzzle at the left edge; x runs along the barrel
    r=np.random.default_rng(k);u=(X+1)/2;v=Y+(noise(k*5+1,4)-.5)*.75*u+(noise(k*5+2,11,3)-.5)*.30*u**.6;u2=u+(noise(k*5+3,6,3)-.5)*.20*u
    ln=r.uniform(.62,.86);wd=.10+.42*np.sin(np.clip(u2/ln,0,1)*np.pi)**.8*r.uniform(.75,1.1);T=np.clip(1-np.abs(v)/wd,0,1)**.75*np.clip(1-u2/ln,0,1)**.42
    f=noise(k*5+4,8,4,.62);st=samp(noise(k*5+6,14,3,.6),u*.5-.5,(v/(.25+u))*.9);T=T*(.10+1.15*f+.62*st)*1.02+np.exp(-((u-.07)/.10)**2-(Y/.075)**2)*.55
    dk=np.exp(-((u-.27)/.07)**2-(Y/.13)**2)*.34;T-=dk+.14*ss(.5,.8,noise(k*5+7,6,4))*u # the dark gap between the glow at the crown and the ball in front of it
    return ramp(np.clip(T,0,1.1)*ss(0,.045,u)*ss(1.0,.75,np.abs(Y))*ss(1,.82,u))
def smoke(k):
    r=np.random.default_rng(k);x=X+(noise(k*3+1,3)-.5)*.95+(noise(k*3+9,8,3)-.5)*.25;y=Y+(noise(k*3+2,3)-.5)*.95+(noise(k*3+8,8,3)-.5)*.25;R=np.hypot(x,y);f=noise(k*3+3,5,5,.6)
    d=np.clip(1-R/.82,0,1)**.8*ss(.28,.78,f*.75+.38*noise(k*3+4,12,3));d*=ss(.98,.62,np.hypot(X,Y));return np.repeat((d/d.max())[...,None]**.9,3,-1)
o=np.zeros((768,1024,3))
for i in range(4):
    for j,fn in enumerate([front,side,smoke]):
        c=fn(11+i*3+j*40);im=Image.fromarray((np.clip(c,0,1)*255).astype('u1')).resize((256,256),Image.LANCZOS);a=np.asarray(im)/255.;a=np.clip(a-.012,0,1);o[j*256:j*256+256,i*256:i*256+256]=a
Image.fromarray((o*255).astype('u1')).save('mf.png');Image.fromarray((o*255).astype('u1')).save('mf.jpg',quality=84)
