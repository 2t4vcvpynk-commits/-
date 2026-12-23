# foliage picture: four sprays (zelkova x2, camphor, box hedge) on a 1024 sheet, alpha cut
import scipy.ndimage as ni
import numpy as np,math,random
from PIL import Image,ImageDraw,ImageFilter
random.seed(11);SS=3;C=512;W=C*SS
def leaf(d,x,y,a,L,w,col,rib):
    c,s=math.cos(a),math.sin(a);P=[]
    prof=[(0,.0),(.12,.55),(.32,1.),(.55,.92),(.78,.5),(1,0)]
    up=[(t*L,k*w/2) for t,k in prof];dn=[(t*L,-k*w/2) for t,k in prof[::-1]]
    T=lambda p:(x+p[0]*c-p[1]*s,y+p[0]*s+p[1]*c)
    k=random.uniform(.80,.95);d.polygon([T(p) for p in up+[(0,0)]],fill=tuple(int(v*k) for v in col)+(255,));d.polygon([T(p) for p in dn+[(L,0)]],fill=col+(255,))
    d.line([T((0,0)),T((L*.96,0))],fill=rib+(255,),width=max(1,int(L*.02)))
def col(h,s,v):
    import colorsys;return tuple(int(255*q) for q in colorsys.hsv_to_rgb(h,s,v))
def spray(kind):
    im=Image.new('RGBA',(W,W),(0,0,0,0));d=ImageDraw.Draw(im);items=[]
    cx,cy=W/2,W*.97
    PH=[random.uniform(0,6.28) for _ in range(3)]
    def inr(x,y):
        a=math.atan2(y-W*.48,x-W/2);R=W*(.37+.045*math.sin(3*a+PH[0])+.035*math.sin(5*a+PH[1])+.025*math.sin(9*a+PH[2]));return (x-W/2)**2+(y-W*.48)**2<R*R
    def twig(x,y,a,L,depth,wd):
        n=int(L/(W*.028));px,py=x,y
        for i in range(n):
            a+=random.uniform(-.10,.10)
            if (px-W/2)**2+(py-W*.48)**2>(W*.44)**2 and py<W*.8:break
            nx,ny=px+math.cos(a)*L/n,py+math.sin(a)*L/n;items.append((0,('l',px,py,nx,ny,max(2,wd*(1-i/n*.6)))));px,py=nx,ny
            if depth>0 and i>1 and random.random()<.5:twig(px,py,a+random.choice([-1,1])*random.uniform(.5,.95),L*random.uniform(.42,.62)*(1-.35*i/n),depth-1,wd*.55)
            if depth<=1 or i>n*.4:
                for sd in(-1,1):
                    if random.random()<.40 and inr(px,py):items.append((random.random(),('f',px,py,a+sd*random.uniform(.5,1.1))))
        inr(px,py) and items.append((random.random(),('f',px,py,a)))
    if kind=='hedge':
        for i in range(1050):
            r=W*.47*math.sqrt(random.random());t=random.uniform(0,6.283);items.append((random.random(),('f',W/2+math.cos(t)*r,W/2+math.sin(t)*r,random.uniform(0,6.283))))
    else:
        for k in range(3 if kind!='camphor' else 4):twig(cx,cy,-math.pi/2+(k-1.2)*.42+random.uniform(-.1,.1),W*random.uniform(.70,.84),2,W*.010)
    items.sort(key=lambda q:q[0])
    for z,q in items:
        if q[0]=='l':d.line(q[1:5],fill=(78,64,50,255),width=int(q[5]))
        else:
            if kind=='camphor':L,w,c=W*random.uniform(.048,.068),W*random.uniform(.024,.030),col(random.uniform(.235,.29),random.uniform(.40,.56),(.27+.34*z)*random.uniform(.9,1.1))
            elif kind=='hedge':L,w,c=W*random.uniform(.036,.052),W*random.uniform(.020,.027),col(random.uniform(.235,.30),random.uniform(.38,.54),(.22+.46*z)*random.uniform(.9,1.1))
            else:L,w,c=W*random.uniform(.044,.064),W*random.uniform(.018,.024),col(random.uniform(.225,.27),random.uniform(.36,.52),(.34+.36*z)*random.uniform(.9,1.12))
            leaf(d,q[1],q[2],q[3],L,w,c,tuple(min(255,int(v*1.25)) for v in c))
    return im.resize((C,C),Image.LANCZOS)
A=Image.new('RGBA',(1024,1024));[A.paste(spray(k),(i%2*C,i//2*C)) for i,k in enumerate(['zelk','zelk','camphor','hedge'])]
a=np.asarray(A).astype('f4');al=a[...,3:]/255
# bleed the leaf colour outwards so that small mips do not go grey
rgb=a[...,:3]*al;w=al.copy();o=rgb/np.maximum(w,1e-3)
for r in(2,5,12,30,80):
    B=lambda q:ni.gaussian_filter(q,(r,r,0),mode='nearest')
    rb,wb=B(rgb),B(w);f=rb/np.maximum(wb,1e-4);k=np.clip(w*3,0,1);o=np.where(w>.5,o,f*(1-k)+o*k) if r==2 else np.where((w>.02)|(done>.02),o,f);done=wb if r==2 else np.maximum(done,wb)
al=np.clip(al*1.05,0,1);Image.fromarray(np.dstack([np.clip(o,0,255),al[...,0]*255]).astype('u1')).save('leaf.webp',quality=88,method=6,exact=True)
Image.alpha_composite(Image.new('RGBA',(1024,1024),(150,165,185,255)),Image.open('leaf.webp').convert('RGBA')).convert('RGB').save('leaf.jpg')
