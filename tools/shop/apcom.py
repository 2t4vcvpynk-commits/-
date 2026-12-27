# what the two halls of the airport share: signs on rods, linked seats, queue belts, columns, vending machines, light slots
from deco import *
WH_=M('flat',0xf2f4f5,.38);WHm=M('flat',0xe6eaec,.5);NAVY=M('flat',0x0b3f78,.3);SKYB=M('flat',0x2f9fd8,.35);GR3=M('flat',0x8a9298,.4);GRD=M('flat',0x33393f,.35);SSm=M('stel',0xc9cdd0,.28,.9);SSd_=M('stel',0x8f9498,.3,.9);TLN=(1,.985,.95);LMN=E_(0xfffaf0,0,4.2)
SEATM=M('leat',0x22303c,.42);SEATB=M('leat',0x2a5f86,.42);FLT=M('vinl',0xc9ccce,.14);FLD=M('vinl',0x7f878d,.16);OAKP=M('hino',0xc09a68,.4);CARP=M('clot',0x4c5a68,.95)
def fl(x0,x1,z0,z1,y,m,sc=2.,s=1):
    P=[(x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0)];t=TS[m['tex']]*sc;U=[(p[0]/t,p[2]/t) for p in P];quad(P if s>0 else P[::-1],m,U if s>0 else U[::-1])
def joints(x0,x1,z0,z1,st,m=None):
    m=m or M('flat',0x9aa0a4,.6);[box(.004,.0015,z1-z0,m,x,.0006,(z0+z1)/2,0) for x in np.arange(x0+st,x1-.01,st)];[box(x1-x0,.0015,.004,m,(x0+x1)/2,.0006,z,0) for z in np.arange(z0+st,z1-.01,st)]
def sign(n,w,x,y,z,ry=0,H=None,both=None,e=.95,t=.10,fr=None):
    h=w/PR[n][4]
    with at(x,y,z,ry):
        box(w+.05,h+.05,t,fr or GRD,0,0,0,.008);pic(n,w,h,0,0,t/2+.0015,rough=.25,e=(0,e));both and pic(both,w,w/PR[both][4],0,0,-t/2-.0015,pi,rough=.25,e=(0,e))
        if H:[(cyl(.012,.012,H-y-h/2,SSm,q*w*.36,(H-y+h/2)/2,0,8,0),cyl(.036,.036,.012,SSm,q*w*.36,H-y-.006,0,12,0)) for q in(-1,1)]
def seatrow(x,z,n,ry=0,m=None,arms=1,tab=None):
    """n linked seats, sitting towards local +z; seat height .43"""
    m=m or SEATM;P=.58
    with at(x,0,z,ry):
        L=n*P;box(L-.1,.05,.07,SSd_,0,.33,-.02,.008)
        for q in ([-L/2+.5,L/2-.5] if n>2 else [0]):loft([(.06,.50,.02,0),(.05,.48,.02,.03),(.045,.09,.015,.08),(.045,.09,.015,.32)],SSm,q,0,0,3)
        for i in range(n):
            c=-L/2+P*(i+.5)
            if tab==i:box(.44,.035,.44,OAKP,c,.42,.0,.012);continue
            loft([(.46,.44,.07,.36),(.50,.48,.09,.385),(.50,.48,.09,.425),(.47,.45,.09,.445)],m,c,0,.03,5);box(.50,.44,.055,m,c,.70,-.235,.025,'x',r=(-.17,0,0));box(.40,.05,.03,SSd_,c,.44,-.22,.006)
        for i in range(n+1):
            if not arms or(tab in(i,i-1) and 0):continue
            c=-L/2+P*i;loft([(.045,.30,.015,.60),(.05,.32,.02,.615),(.045,.30,.015,.63)],GRD,c,0,.0,3);box(.022,.22,.03,SSm,c,.49,.11,.004);box(.022,.22,.03,SSm,c,.49,-.12,.004)
def post(x,z,c=0x0b3f78):lathe([(.0,.0),(.17,0),(.17,.012),(.05,.028),(.026,.05)],SSm,x,0,z,20);cyl(.026,.026,.86,SSm,x,.48,z,12,0);cyl(.036,.036,.075,M('flat',c,.35),x,.945,z,14,.006)
def belt(P,c=0x0b3f78):
    """retractable queue barrier through the points"""
    m=M('clot',c,.7)
    for p in P:post(*p,c=c)
    for a,b in zip(P,P[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]);box(L-.05,.046,.003,m,(a[0]+b[0])/2,.945,(a[1]+b[1])/2,0,r=(0,-math.atan2(b[1]-a[1],b[0]-a[0]),0))
def column(x,z,H,r=.28):
    cyl(r,r,H,WH_,x,H/2,z,32,0);cyl(r+.006,r+.006,1.1,SSm,x,.55,z,32,0);cyl(r+.02,r+.02,.10,GRD,x,.05,z,32,.004);[cyl(r+.003,r+.003,.008,GR3,x,y,z,32,0) for y in(2.3,3.5)];lathe([(r,0),(r+.05,0),(r+.05,.02),(r,.02)],LMN,x,H-.16,z,32)
def vend(x,z,k,ry=0):
    c=[0xeceeef,0xc0281c][k];b=M('flat',c,.28);PST=M('flat',0x24272b,.25)
    with at(x,0,z,ry):
        W,Hh,Dp=.96,1.83,.70;box(W,Hh-.06,Dp-.06,b,0,Hh/2+.03,-.03,.012);box(W-.06,.06,Dp-.1,PST,0,.03,-.03,0);f=Dp/2
        bx(-W/2,W/2,1.66,Hh,f-.06,f,b,.01);bx(-W/2,-W/2+.03,.78,1.66,f-.06,f,b,.004);bx(W/2-.03,W/2,.78,1.66,f-.06,f,b,.004);bx(-W/2,W/2,.06,.78,f-.06,f,b,.01);pic(f'vh{k}',.86,.17,0,1.745,f+.0015,e=(0,1.1))
        bx(-W/2+.03,W/2-.03,.78,1.66,f-.20,f-.18,E_(0xffffff,0,1.5),0);area((0,1.63,f-.08),.8,.05,5,(1,1,1))
        for r in range(3):
            y=.83+r*.275;bx(-W/2+.03,W/2-.03,y-.018,y,f-.18,f-.045,WPL,0)
            for i in range(11):
                X=-.40+i*.080
                if (r+k)%3==2 or r==0:can((i*2+r*3+k*5)%16,X,y,f-.105,0,10)
                else:pet((i+r*4+k*3)%14,X,y,f-.105,0,.98,10)
                box(.050,.018,.006,LG,X,y-.030,f-.044,.001);box(.026,.010,.004,E_(0x40a0ff if i%4 else 0xff5a40,0,1.2),X,y-.030,f-.040,0)
            pic('rail',.88,.022,0,y-.010,f-.0435)
        quad([(-W/2+.03,.78,f-.01),(W/2-.03,.78,f-.01),(W/2-.03,1.66,f-.01),(-W/2+.03,1.66,f-.01)],GLS)
        pic('vpay',.30,0,.25,.655,f+.0015,rough=.3,e=(0,.5));bx(-.40,.40,.20,.42,f-.012,f+.004,PST,.012);bx(-.37,.37,.22,.40,f+.002,f+.010,M('flat',0x15171a,.15),.01)
def slot(x0,x1,z0,z1,H,e=40,c=TLN):bx(x0,x1,H-.012,H+.02,z0,z1,LMN,0);area(((x0+x1)/2,H-.02,(z0+z1)/2),x1-x0,z1-z0,e,c)
def tac(k,x,z,ry=0):pic('tac_'+k,.298,.298,x,.0035,z,ry,-pi/2,rough=.6)
def pot(x,z,h,kind,seed,r=.26):plant(x,z,h,kind,seed,pot=M('ston',0xe6e8e8,.35),r=r)
def glassX(x0,x1,z,H,mull=1.5,rails=(1.1,3.2),fr=SSm,s=1):   # a curtain wall along x
    n=max(1,round((x1-x0)/mull));w=(x1-x0)/n
    for i in range(n+1):bx(x0+i*w-.03,x0+i*w+.03,0,H,z-.07,z+.07,fr,.004)
    for y in(.04,)+tuple(rails)+(H-.04,):bx(x0,x1,y-.03,y+.03,z-.05,z+.05,fr,.003)
    for i in range(n):a,b=x0+i*w+.03,x0+(i+1)*w-.03;quad([(a,.07,z),(b,.07,z),(b,H-.07,z),(a,H-.07,z)],GLS);quad([(b,.07,z),(a,.07,z),(a,H-.07,z),(b,H-.07,z)],GLS)
def uniformpc(x,y,z,ry,n='kio',w=.44):   # a monitor on its stand with keyboard
    with at(x,y,z,ry):box(w+.03,w*.62+.03,.02,BLK,0,.30,0,.006);pic(n,w,w*.62,0,.30,.0112,e=(0,1.05),rough=.15);box(.035,.17,.03,BLK,0,.09,-.02,.002);box(.22,.012,.16,BLK,0,.006,0,.003);box(.40,.02,.14,GRD,0,.01,.21,.004)
