# common materials and shop fittings (wallX/wallZ/flat as in the izakaya)
import re
_s=open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/mats.py').read()
_s=re.sub(r"PR\['","PR.get('",_s) if 0 else _s
exec(_s)
import lights
from lights import area,point
rnd=random.Random(23)
WPL=M('flat',0xf1f1ee,.45);LG=M('flat',0xc9cccd,.4);MG=M('flat',0x8d9296,.45);DG=M('flat',0x3a3e42,.45);ALU=M('stel',0xc4c8ca,.35,.85);PRW=M('prt',None,.35)
LED=E_(0xfbfcff,0,4.5);LEDw=E_(0xfff0dc,0,4.5);LEDs2=E_(0xffffff,0,3)
def bx(x0,x1,y0,y1,z0,z1,m,b=.003,g=None):box(x1-x0,y1-y0,z1-z0,m,(x0+x1)/2,(y0+y1)/2,(z0+z1)/2,b,g)
def pbox(front,w,h,d,x,y,z,side,ry=0,rough=.45,b=0,top=None):
    """a carton: plain body, the printed front laid on it (front faces +z)"""
    with at(x,y+h/2,z,ry):box(w,h,d,side,0,0,0,b);pic(front,w-.002,h-.002,0,0,d/2+.0012,rough=rough)
AV={}
from PIL import Image as _I
_im=_I.open(D+f'tx/prt_{ATL}.png').convert('RGB')
def avg(n):   # the main colour of a printed picture, for the plain sides
    if n not in AV:
        u=PR[n];S=_im.width;c=_im.crop((int(u[0]*S),int((1-u[3])*S),int(u[2]*S),int((1-u[1])*S)));a=np.asarray(c).reshape(-1,3)/255.;e=np.asarray(c.crop((0,0,c.width,max(2,c.height//6)))).reshape(-1,3)/255.;AV[n]=tuple((e.mean(0)*.7+a.mean(0)*.3))
    return AV[n]
_mc={}
def side(n,r=.45):
    if n not in _mc:_mc[n]=M('flat',avg(n),r)
    return _mc[n]
# ------------------------------------------------ goods (front towards +z, standing on y)
import lib
TILT=0
PETB=[(0x6a7a28,.1),(0x3c5a20,.1),(0x8a4a14,.1),(0x6a3414,.1),(0xd4e2e6,.06),(0xd8e2e4,.06),(0xb86a1c,.1),(0xc8a07a,.2),(0xe0e4dc,.15),(0xf08a18,.2),(0x24100a,.06),(0x3a1450,.08),(0xd8dcb0,.1),(0xd4e2e0,.06)]
CAP=[M('flat',c,.35) for c in(0xffffff,0x2a8a3a,0xf0f0ea,0xd82a20,0x2a6ac8,0x1c1c1c,0xf0a020)]
def pet(k,x,y,z,ry=0,s=1,seg=8,far=0):
    k%=14;c,r=PETB[k];r0=.032*s;h=.205*s;m=M('flat',c,r)
    
    if far:lathe([(r0,0),(r0,h*.7),(r0*.42,h*.94)],m,x,y,z,6);lathe([(r0*.46,h*.94),(r0*.46,h*1.02),(0,h*1.025)],CAP[(k*3+1)%7],x,y,z,6);return
    lathe([(r0*.9,0),(r0,.008*s),(r0,h*.66),(r0*.92,h*.76),(r0*.42,h*.94)],m,x,y,z,seg,(0,ry,0));lathe([(r0*.46,h*.94),(r0*.46,h*1.02),(0,h*1.025)],CAP[(k*3+1)%7],x,y,z,8);label(f'pet{k}',r0+.0010,x,y+h*.27,z,h*.34,3.6,ry,7,.35)
def can(k,x,y,z,ry=0,seg=8,big=0,far=0):
    k%=16;h=.122 if not big else .165;r=.031;label(f'can{k}',r,x,y,z,h-.006,3.8,ry,7,.25);lathe([(r,h-.006),(r*.84,h),(0,h-.003)],ALU,x,y,z,seg if not far else 6)
def cupn(k,x,y,z,ry=0,s=1,far=0):
    k%=10;h=.105*s if k%3 else .07*s;r=.045*s if k%3 else .062*s;n=f'cup{k}'
    if far:lathe([(r*.78,.0),(r,h)],M('prt',None,.5),x,y,z,8,(0,ry,0),-1.9,1.9,uv=PR[n]);pic(f'lid{k}',r*1.35,r*1.35,x,y+h+.0065,z,ry,-pi/2);return
    u=PR[n];lathe([(r*.78,.0),(r,h)],M('prt',None,.5),x,y,z,10,(0,ry,0),-1.9,1.9,uv=u);lathe([(r*1.03,h),(r*1.03,h+.004),(0,h+.005)],WPL,x,y,z,10);pic(f'lid{k}',r*1.35,r*1.35,x,y+h+.0065,z,ry,-pi/2)
def bagp(n,x,y,z,w=.15,h=.2,t=.055,ry=0,tilt=0,rz=0,far=0):
    """a pillow bag: flat crimped ends, blown up in the middle"""
    u=PR[n];m=M('prt',None,.28);mm=dict(m);mm['uv']=u
    def f(a,b):
        e=(1-(2*a-1)**4)*(1-(2*b-1)**6);cr=.004*math.sin(a*19)*((abs(2*b-1))**5);return((a-.5)*w*(1-.04*math.sin(pi*b)),b*h,t*.5*e+cr)
    with at(x,y,z,ry,1,tilt,rz):surf(f,2 if far else 4,3 if far else 5,mm,ang=80);far or surf(lambda a,b:(lambda p:(-p[0],p[1],-p[2]))(f(a,b)),2,1,side(n,.3))
def onig(k,x,y,z,ry=0,tilt=0):
    w,h,d=.1,.088,.034;u=PR[f'oni{k%8}'];m=M('prt',None,.3)
    P=np.array([(-w/2,0,d/2),(w/2,0,d/2),(.012,h,d/2),(-.012,h,d/2)]);U=[(u[0],u[1]),(u[2],u[1]),(u[0]+(u[2]-u[0])*.62,u[3]),(u[0]+(u[2]-u[0])*.38,u[3])]
    with at(x,y,z,ry,1,tilt):quad(P,m,U);prism([(-w/2,0),(w/2,0),(.012,h),(-.012,h)],d,M('flat',0x1b221d,.3),0,0,-.0006)
def sand(k,x,y,z,ry=0):
    w,h,d=.115,.105,.07;u=PR[f'snd{k%4}'];m=M('prt',None,.25)
    with at(x,y,z,ry):quad([(-w/2,0,d/2),(w/2,0,d/2),(w/2,h,d/2-.004),(-w/2,h,d/2-.004)],m,[(u[0],u[1]),(u[2],u[1]),(u[2],u[3]),(u[0],u[3])]);prism([(d/2-.0012,0),(d/2-.0052,h),(-d/2,.0)],w,M('flat',0xf2e6cc,.4),0,0,0,-pi/2)
def tray(n,x,y,z,w,d,h=.035,ry=0,tilt=0,body=None):   # a lidded tray lying down, its picture on top
    with at(x,y,z,ry,1,tilt):loft([(w*.92,d*.9,.012,0),(w,d,.014,h)],body or M('flat',0x1a1919,.3),0,0,0,1,cap=(0,1));pic(n,w*.97,d*.95,0,h+.0012,0,0,-pi/2,rough=.18)
def rowx(x0,x1,step,f,jit=.0):
    n=max(1,int((x1-x0)/step));s=(x1-x0)/n
    for i in range(n):f(i,x0+(i+.5)*s+rnd.uniform(-jit,jit))
def rail(x0,x1,y,z,ry=0):   # price strip along a shelf edge (length measured along local x)
    L=x1-x0;n=max(1,round(L/.92));w=L/n
    for i in range(n):pic('rail',w,.034,x0+(i+.5)*w,y,z,ry,-.12)
def fill(kind,x0,x1,y,z,deep=2,k0=0,h=.3):
    """one shelf board of goods along x, front row at z, further rows behind it (−z)"""
    if kind=='pet':
        k=k0
        for i in range(int((x1-x0)/.071)):
            if i%3==0:k+=1
            for r in range(deep):pet(k,x0+.036+i*.071,y,z-.034-r*.069,rnd.uniform(-.25,.25),far=r)
    elif kind=='can' or kind=='canb':
        k=k0
        for i in range(int((x1-x0)/.068)):
            if i%3==0:k+=1
            for r in range(deep):
                can(k,x0+.034+i*.068,y,z-.033-r*.068,rnd.uniform(-.3,.3),big=kind=='canb',far=r)
                if h>.27 and kind=='can' and r==0:can(k,x0+.034+i*.068,y+.123,z-.033-r*.068,rnd.uniform(-.3,.3))
    elif kind=='bag':
        def f(i,x):
            k=(k0+i//2)%16
            for r in range(deep):bagp(f'bag{k}',x+rnd.uniform(-.004,.004),y,z-.035-r*.07,.142,.193,.06,rnd.uniform(-.06,.06),-.06,far=r)
        rowx(x0,x1,.15,f)
    elif kind=='box':
        def f(i,x):
            k=(k0+i//2)%18;w=.15;hh=.097
            for r in range(deep):
                for v in range((1 if r else 2) if h>.23 else 1):pbox(f'bx{k}',w,hh*(2 if r and h>.23 else 1),.042,x,y+v*.0975,z-.024-r*.05,side(f'bx{k}'),rnd.uniform(-.02,.02))
        rowx(x0,x1,.158,f)
    elif kind=='cup':
        def f(i,x):
            k=(k0+i//2)%10
            for r in range(deep):
                for v in range(2):cupn(k,x,y+v*(.11 if k%3 else .075),z-.05-r*.1,rnd.uniform(-.2,.2),far=r)
        rowx(x0,x1,.112 if 1 else .13,f)
    elif kind=='oni':
        def f(i,x):
            for r in range(deep):onig(k0+i//2,x,y,z-.02-r*.045,rnd.uniform(-.05,.05),-.12)
        rowx(x0,x1,.107,f)
    elif kind=='snd':
        rowx(x0,x1,.125,lambda i,x:[sand(k0+i//2,x,y,z-.04-r*.08,rnd.uniform(-.05,.05)) for r in range(deep)])
    elif kind in('ben','bowl','swt','brd','meat','fish','soz'):
        n,w,d,q=dict(ben=(6,.235,.165,2),bowl=(6,.165,.165,2),swt=(6,.092,.092,1),brd=(8,.15,.11,1),meat=(6,.2,.145,1),fish=(6,.2,.145,1),soz=(8,.2,.145,1))[kind]
        def f(i,x):
            k=(k0+i//(1 if w>.14 else 2))%n
            for r in range(max(1,deep)):
                zz=z-d/2-.004-r*(d+.006);top=rnd.choice([1,2,2,3]) if q>1 else 1
                if kind=='brd':bagp(f'brd{k}',x,y+.02,zz+.05,.148,.11,.075,rnd.uniform(-.1,.1),-1.05);continue
                if kind=='swt':
                    lathe([(.03,0),(.042,.062)],side(f'swt{k}',.2),x,y,zz,9);pic(f'swt{k}',.076,.076,x,y+.0635,zz,0,-pi/2,rough=.15);continue
                hh={'ben':.036,'bowl':.05}.get(kind,.024)
                yy=lib.ST[-1][1,3]+y if TILT else 0;tl=0 if not TILT else .22 if yy<.6 else .5 if yy<1 else .85 if yy<1.3 else 1.15
                if tl>.8 and r:continue
                if tl:zz=z-d/2*math.cos(tl)-.004-r*(d+.006);top=min(top,2)
                for v in range(top):tray(f'{kind}{k}',x+rnd.uniform(-.003,.003),y+(v*hh)*math.cos(tl)+d/2*math.sin(tl)*.9,zz+v*hh*math.sin(tl)-(.05 if tl>.8 else 0),w-.008,d,hh-.002,rnd.uniform(-.03,.03),tl,M('flat',0xf0f0ee,.3) if kind in('meat',) or(kind=='fish' and k>2) else None)
        rowx(x0,x1,w+.004,f)
    elif kind=='ctn':
        rowx(x0,x1,.078,lambda i,x:[pbox(f'ctn{(k0+i//3)%8}',.07,.14,.07,x,y,z-.037-r*.074,side(f'ctn{(k0+i//3)%8}'),0) or prism([(-.035,0),(.035,0),(.004,.035),(-.004,.035)],.07,side(f'ctn{(k0+i//3)%8}'),x,y+.14,z-.037-r*.074,pi/2) for r in range(deep)])
    elif kind=='dly':
        def f(i,x):
            k=(k0+i//2)%10
            for r in range(deep):
                zz=z-.03-r*.065
                if r:box(.076,.13,.05,side(f'dly{k}',.3),x,y+.065,zz,0)
                elif k<5:lathe([(.036,0),(.038,.13),(.02,.15),(.012,.17)],side(f'dly{k}',.3),x,y,zz,10,sc=(1,.72));pic(f'dly{k}',.062,.095,x,y+.07,zz+.0285);lathe([(.013,.168),(.013,.19),(0,.192)],WPL,x,y,zz,8);box(.03,.008,.012,WPL,x,y+.19,zz+.012,.002)
                else:pbox(f'dly{k}',.085,.125,.03,x,y,zz,side(f'dly{k}'),0)
        rowx(x0,x1,.095,f)
    elif kind=='tin':
        rowx(x0,x1,.08,lambda i,x:[(lathe([(.037,0),(.037,.184),(0,.182)],ALU,x,y,z-.038-r*.076,6) if r else 0) if r else (label(f'tin{(k0+i//3)%8}',.0365,x,y+v*.062+.003,z-.038-r*.076,.055,3.4,rnd.uniform(-.3,.3),8,.35),lathe([(.0365,.057),(.038,.060),(0,.059)],ALU,x,y+v*.062,z-.038-r*.076,9)) for r in range(deep) for v in range(1 if r else 3)])
    elif kind=='sau':
        def f(i,x):
            k=(k0+i//3)%8;c=[0x1c0c08,0xc8963c,0xd8d8c0,0xd8d49a,0x8a5a14,0x180c08,0xc81c10,0x4a3010][k]
            for r in range(deep):zz=z-.034-r*.068;lathe([(.03,0),(.031,.13),(.014,.18),(.013,.205)],M('flat',c,.1),x,y,zz,5 if r else 8);r or label(f'sau{k}',.0316,x,y+.03,zz,.08,2.6,0,7);lathe([(.0145,.2),(.0145,.222),(0,.224)],[RED,WPL,BLU,GRE,YEL,RED,RED,GRE][k],x,y,zz,8)
        rowx(x0,x1,.071,f)
def pegstrip():pass
def shelving(x0,x1,z,y0,ys,kinds,dp=.42,back=1,m=WPL,deep=2,k0=0,hs=None,rails=1):
    """boards against a wall behind z; goods face +z. z = front edge"""
    W=x1-x0
    if back:box(W,(ys[-1]+.45)-y0,.02,m,(x0+x1)/2,(ys[-1]+.45+y0)/2,z-dp,.001)
    for i,y in enumerate(ys):
        box(W,.018,dp,m,(x0+x1)/2,y-.009,z-dp/2,.002);box(W,.04,.012,LG,(x0+x1)/2,y-.012,z+.004,.002)
        if rails:rail(x0+.01,x1-.01,y-.012,z+.0118)
        k=kinds[i%len(kinds)]
        if k:
            K=k if isinstance(k,(list,tuple)) else [k];w=(W-.03)/len(K);h=(ys[i+1]-y if i+1<len(ys) else .4)
            for j,kk in enumerate(K):fill(kk,x0+.015+j*w,x0+.015+(j+1)*w,y,z-.012,deep,k0+i*3+j*5,h)
def gondola(x,z0,z1,kL,kR,h=1.42,w=.86,k0=0,endf=None,endb=None,ys=(.16,.48,.79,1.08)):
    """double shelf running along z, its two faces towards −x and +x"""
    L=z1-z0;zc=(z0+z1)/2
    box(w,.12,L,LG,x,.06,zc,.004);box(.035,h-.1,L,WPL,x,(h+.1)/2,zc,.003);box(.05,.03,L+.02,LG,x,h,zc,.004)
    for s,ks,ry in((1,kR,pi/2),(-1,kL,-pi/2)):
        with at(x,0,zc,ry):   # local: x along the shelf, +z away from the spine
            for i,y in enumerate(ys):
                d=w/2-.02 if i<1 else w/2-.05-i*.02;box(L-.01,.018,d-.02,WPL,0,y-.009,d/2,.002);box(L-.01,.04,.012,LG,0,y-.012,d,.002);rail(-L/2+.02,L/2-.02,y-.012,d+.0078)
                k=ks[i%len(ks)];K=k if isinstance(k,(list,tuple)) else [k];ww=(L-.05)/len(K);hh=(ys[i+1]-y if i+1<len(ys) else h-y)
                for j,kk in enumerate(K):fill(kk,-L/2+.025+j*ww,-L/2+.025+(j+1)*ww,y,d-.012,2,k0+i*3+j*4+(7 if s>0 else 0),hh)
    for e,zz,ry in((endf,z1,0),(endb,z0,pi)):
        if e:
            with at(x,0,zz,ry):
                box(w,h-.1,.02,WPL,0,(h+.1)/2,.012,.002)
                for i,y in enumerate(ys):d=.3-i*.02;box(w,.018,d,WPL,0,y-.009,d/2+.02,.002);box(w,.04,.012,LG,0,y-.012,d+.02,.002);rail(-w/2+.01,w/2-.01,y-.012,d+.028);fill(e[i%len(e)],-w/2+.02,w/2-.02,y,d+.008,2,k0+i*5,(ys[i+1]-y if i+1<len(ys) else h-y))
        else:box(w-.03,h-.2,.02,WPL,x,(h)/2+.05,zz-.01 if ry==0 else zz+.01,.002)
def led(x0,x1,z0,z1,H,e=60,m=None,k=0):   # recessed ceiling strip
    bx(x0,x1,H-.006,H+.02,z0,z1,m or LED,.002);bx(x0-.02,x1+.02,H-.003,H+.03,z0-.02,z1+.02,WPL,.002);w,h=x1-x0,z1-z0;area(((x0+x1)/2,H-.012,(z0+z1)/2),w,h,e)
def dome(x,H,z):lathe([(.0,-.055),(.03,-.05),(.045,-.03),(.048,-.012)],BKG,x,H,z,14);lathe([(.055,-.014),(.06,-.01),(.06,0)],WPL,x,H,z,16)
def sprk(x,H,z):lathe([(0,-.03),(.012,-.03),(.014,-.004),(.035,-.003),(.036,0)],ALU,x,H,z,10)
def aircon(x,z,H):
    with at(x,H,z):
        loft([(.9,.9,.04,-.022),(.94,.94,.05,-.012),(.94,.94,.05,.004)],WPL,0,0,0,3);box(.44,.004,.44,MG,0,-.0235,0,0);[box(.42,.005,.006,WPL,0,-.0275,-.2+i*.0365,0) for i in range(12)]
        for i in range(4):box(*((.6,.006,.055) if i<2 else (.055,.006,.6)),BLK,*((0,-.0235,(-1)**i*.36) if i<2 else ((-1)**i*.36,-.0235,0)),0)
def ceilgrid(x0,x1,z0,z1,H,st=.6):
    flat(x0,x1,z0,z1,H,-1,M('flat',0xe6e5e0,.9))
    for i in range(1,int((x1-x0)/st)+1):box(.004,.003,z1-z0,M('flat',0xb4b4ae,.8),x0+i*st,H-.0012,(z0+z1)/2,0,'z')
    for i in range(1,int((z1-z0)/st)+1):box(x1-x0,.003,.004,M('flat',0xb4b4ae,.8),(x0+x1)/2,H-.0012,z0+i*st,0,'x')
def basketb(x,y,z,m,ry=0,n=1):
    for k in range(n):
        with at(x,y+k*.055,z,ry):
            loft([(.36,.25,.03,0),(.45,.31,.035,.2)],m,0,0,0,2,cap=(1,0));loft([(.45,.31,.035,.2),(.44,.30,.03,.2),(.35,.24,.03,.008)],m,0,0,0,2,cap=(0,1));loft([(.47,.33,.035,.19),(.475,.335,.035,.2),(.47,.33,.035,.21),(.445,.305,.03,.21)],m,0,0,0,2,cap=(0,0))
            if k==n-1:[tube([(-.2,.205,s*.02),(-.17,.215,s*.06),(.17,.215,s*.06),(.2,.205,s*.02)],.006,BLK,5,2) for s in(-1,1)]
def frontglass(x0,x1,z,H,doors=(),sill=.0,fr=ALU,kick=.12,trans=2.25,mull=1.5):
    """street front: glass, aluminium posts; doors = [(a,b)] two sliding leaves"""
    gl=GLS;xs=[x0]+[v for d in doors for v in d]+[x1]
    for i in range(0,len(xs),2):
        a,b=xs[i],xs[i+1]
        if b-a<.05:continue
        n=max(1,round((b-a)/mull));w=(b-a)/n
        for k in range(n+1):bx(a+k*w-.03,a+k*w+.03,0,H,z-.05,z+.05,fr,.004)
        bx(a,b,0,kick,z-.045,z+.045,fr,.004);bx(a,b,trans-.03,trans+.03,z-.045,z+.045,fr,.004);bx(a,b,H-.06,H,z-.045,z+.045,fr,.004);quad([(b,kick,z),(a,kick,z),(a,H,z),(b,H,z)],gl)
    for a,b in doors:
        bx(a-.05,a+.02,0,H,z-.07,z+.05,fr,.004);bx(b-.02,b+.05,0,H,z-.07,z+.05,fr,.004);bx(a,b,2.14,2.34,z-.09,z+.06,fr,.006);quad([(b,2.3,z),(a,2.3,z),(a,H,z),(b,H,z)],gl);box(b-a,.012,.09,ALU,(a+b)/2,.004,z-.02,.002);c=(a+b)/2
        for p,q in((a,c),(c,b)):
            for v in(p+.025,q-.025):bx(v-.024,v+.024,.01,2.14,z-.05,z-.02,fr,.003)
            for y0,y1 in((.01,.13),(2.08,2.14)):bx(p,q,y0,y1,z-.05,z-.02,fr,.003)
            quad([(q,.1,z-.035),(p,.1,z-.035),(p,2.1,z-.035),(q,2.1,z-.035)],gl)
