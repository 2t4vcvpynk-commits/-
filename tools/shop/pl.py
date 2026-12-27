# drawing helpers for everything printed: made-up brands only
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,json,random,math
rnd=random.Random(5);FN=dict(dela='DelaGothicOne-Regular',maru='ZenMaruGothic-Bold',klee='KleeOne-SemiBold',reg='ReggaeOne-Regular',pen='YuseiMagic-Regular',boku='YujiBoku-Regular',fude='YujiSyuku-Regular',anti='ZenAntique-Regular');_f={}
def F(n,s):
    s=max(4,int(s));k=(n,s)
    if k not in _f:_f[k]=ImageFont.truetype('fonts/'+FN[n]+'.ttf',s)
    return _f[k]
P={};Q=3
def hx(c):
    if isinstance(c,str) and len(c)==4:c='#'+''.join(x*2 for x in c[1:])
    return tuple(int(c[i:i+2],16) for i in(1,3,5)) if isinstance(c,str) else tuple(int(v) for v in c)
def mix(a,b,t):a,b=hx(a),hx(b);return tuple(int(x+(y-x)*t) for x,y in zip(a,b))
def new(w,h,c0,c1=None,ang=0):
    w*=Q;h*=Q
    if c1 is None:im=Image.new('RGB',(w,h),hx(c0))
    else:
        y,x=np.mgrid[0:h,0:w];t=(x/w*math.sin(ang)+y/h*math.cos(ang));t=((t-t.min())/(t.max()-t.min()))[...,None];im=Image.fromarray(np.uint8(np.array(hx(c0))*(1-t)+np.array(hx(c1))*t))
    return im,ImageDraw.Draw(im)
SC=[1.]
def put(n,im):P[n]=im.resize((max(8,round(im.width*SC[0]/Q)),max(8,round(im.height*SC[0]/Q))),Image.LANCZOS)
def T(d,x,y,s,f,sz,c,a='mm',o=0,oc=(255,255,255)):d.text((x*Q,y*Q),s,font=F(f,sz*Q),fill=hx(c),anchor=a,stroke_width=int(o*Q),stroke_fill=hx(oc))
def fitT(d,x,y,s,f,sz,c,w,a='mm',o=0,oc=(255,255,255)):
    L=F(f,sz*Q).getlength(s)/Q;T(d,x,y,s,f,sz*min(1,w/L),c,a,o,oc)
def V(d,x,y0,y1,s,f,sz,c,o=0,oc=(255,255,255)):
    st=min(sz*1.05,(y1-y0)/len(s))
    for i,ch in enumerate(s.replace('ー','｜')):T(d,x,y0+st*(i+.5),ch,f,min(sz,st),c,o=o,oc=oc)
def R(d,x0,y0,x1,y1,c,r=0,ol=None,w=1):
    b=(x0*Q,y0*Q,x1*Q-1,y1*Q-1);(d.rounded_rectangle(b,r*Q,fill=c and hx(c),outline=ol and hx(ol),width=int(w*Q)) if r else d.rectangle(b,fill=c and hx(c),outline=ol and hx(ol),width=int(w*Q)))
def E(d,x,y,rx,ry,c,ol=None,w=1):d.ellipse(((x-rx)*Q,(y-ry)*Q,(x+rx)*Q,(y+ry)*Q),fill=c and hx(c),outline=ol and hx(ol),width=int(w*Q))
def noise(im,am,seed=0,sz=1):
    a=np.asarray(im).astype(float);r=np.random.default_rng(seed).normal(size=(im.height//sz+1,im.width//sz+1));n=np.kron(r,np.ones((sz,sz)))[:im.height,:im.width];return Image.fromarray(np.uint8(np.clip(a+n[...,None]*am,0,255)))
_yx={}
def lump(im,x,y,rx,ry,c,rot=0,ns=.12,seed=0,hl=.35,dark=.5,irr=.12):
    """one shaded, slightly rough thing seen from the front: fruit, fried chicken, a rice ball…"""
    x*=Q;y*=Q;rx*=Q;ry*=Q;m=int(max(rx,ry)*1.35)+2;x0,y0=int(x-m),int(y-m);W=2*m;r=np.random.default_rng(seed+int(x*7+y*13));Y,X=np.mgrid[0:W,0:W].astype(float);X-=x-x0;Y-=y-y0
    cr,sr=math.cos(rot),math.sin(rot);u=(X*cr+Y*sr)/rx;v=(-X*sr+Y*cr)/ry;a=np.arctan2(v,u);k=1+irr*(np.sin(a*3+r.uniform(0,6))*.5+np.sin(a*5+r.uniform(0,6))*.3+np.sin(a*2+r.uniform(0,6))*.4);rr=np.hypot(u,v)/k;al=np.clip((1-rr)*min(rx,ry)*.8,0,1)
    z=np.sqrt(np.clip(1-rr**2,0,1));L=np.clip(-u*.35-v*.55+z*.75,0,1);n=r.normal(size=(W//3+1,W//3+1));n=np.asarray(Image.fromarray(np.float32(n)).resize((W,W),Image.BICUBIC));sh=dark+(1-dark)*L*1.15+n*ns;col=np.array(hx(c))*sh[...,None]+255*hl*(np.clip(L-.82,0,1)/.18)[...,None]**2
    b=(max(x0,0),max(y0,0),min(x0+W,im.width),min(y0+W,im.height))
    if b[2]<=b[0] or b[3]<=b[1]:return
    s=np.s_[b[1]-y0:b[3]-y0,b[0]-x0:b[2]-x0];bg=np.asarray(im.crop(b)).astype(float);im.paste(Image.fromarray(np.uint8(np.clip(bg*(1-al[s][...,None])+col[s]*al[s][...,None],0,255))),b[:2])
def rice(im,x0,y0,x1,y1,n=260,seed=0,c=(250,248,240)):
    r=random.Random(seed);d=ImageDraw.Draw(im);R(d,x0,y0,x1,y1,mix(c,(200,196,180),.5),6)
    for _ in range(n):x=r.uniform(x0+2,x1-2);y=r.uniform(y0+2,y1-2);a=r.uniform(0,3.1);k=r.uniform(.9,1.02);l=2.6;d.line(((x-math.cos(a)*l)*Q,(y-math.sin(a)*l)*Q,(x+math.cos(a)*l)*Q,(y+math.sin(a)*l)*Q),fill=tuple(int(min(255,v*k)) for v in c),width=int(2.2*Q))
def noodles(im,x,y,rx,ry,c,n=60,seed=0):
    r=random.Random(seed);d=ImageDraw.Draw(im)
    for i in range(n):
        a=r.uniform(0,6.28);q=r.uniform(.1,.8);cx=x+math.cos(a)*rx*q*.6;cy=y+math.sin(a)*ry*q*.6;s=r.uniform(.25,.55);d.arc(((cx-rx*s)*Q,(cy-ry*s)*Q,(cx+rx*s)*Q,(cy+ry*s)*Q),r.uniform(0,360),r.uniform(360,560),fill=mix(c,(120,80,20) if r.random()<.3 else (255,240,200),r.uniform(0,.35)),width=int(2.6*Q))
def leaf(im,x0,y0,x1,y1,n=60,seed=0,cs=('#4a8a2a','#7ab84a','#2f6a22','#a8d070')):
    r=random.Random(seed)
    for _ in range(n):lump(im,r.uniform(x0,x1),r.uniform(y0,y1),r.uniform(4,9),r.uniform(2.5,5),r.choice(cs),r.uniform(0,3),.18,r.randrange(999),.1,.45,.35)
def pack(f,S=2048,g=3):
    A=Image.new('RGB',(S,S),(128,128,128));R_={};sky=np.zeros(S,int)   # skyline packing
    for k,im in sorted(P.items(),key=lambda e:(-e[1].size[1],-e[1].size[0],e[0])):
        w,h=im.size;W=w+2*g;H=h+2*g;top=np.lib.stride_tricks.sliding_window_view(sky,W).max(1);x=int(np.argmin(top));y=int(top[x])
        if y+H>S:raise SystemExit(f'atlas full at {k}: area used %.2f'%(sum(i.width*i.height for i in P.values())/S/S))
        sky[x:x+W]=y+H;A.paste(Image.fromarray(np.pad(np.asarray(im),((g,g),(g,g),(0,0)),'edge')),(x,y));R_[k]=[(x+g)/S,1-(y+g+h)/S,(x+g+w)/S,1-(y+g)/S,w/h]
    print(len(P),'pictures, height',sky.max(),'of',S);A.save(f'tx/prt_{f}.png');json.dump(R_,open(f'tx/prt_{f}.json','w'))

def fillin(f,g=3):
    """adds what is in P to a finished sheet, into its gaps; everything already there keeps its place"""
    A=Image.open(f'tx/prt_{f}.png').convert('RGB');R_=json.load(open(f'tx/prt_{f}.json'));S=A.width;O=np.zeros((S,S),bool)
    for x0,v0,x1,v1,_ in R_.values():O[max(0,round((1-v1)*S)-g):round((1-v0)*S)+g,max(0,round(x0*S)-g):round(x1*S)+g]=1
    for k,im in sorted(P.items(),key=lambda e:-e[1].size[0]*e[1].size[1]):
        w,h=im.size;W=w+2*g;H=h+2*g;c=np.pad(O.astype(np.int64).cumsum(0).cumsum(1),((1,0),(1,0)));q=c[H:,W:]-c[:-H,W:]-c[H:,:-W]+c[:-H,:-W];y,x=np.unravel_index(np.argmin(q),q.shape)
        if q[y,x]:raise SystemExit(f'no gap for {k} {w}x{h}')
        O[y:y+H,x:x+W]=1;A.paste(Image.fromarray(np.pad(np.asarray(im),((g,g),(g,g),(0,0)),'edge')),(int(x),int(y)));R_[k]=[(int(x)+g)/S,1-(int(y)+g+h)/S,(int(x)+g+w)/S,1-(int(y)+g)/S,w/h]
    print('added',list(P));A.save(f'tx/prt_{f}.png');json.dump(R_,open(f'tx/prt_{f}.json','w'))
