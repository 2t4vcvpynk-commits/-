# the cabin of a small jet, 2-2, twelve rows. nose at +x; row r at x = 4.9-(r-1)*.8; A C on the left (-z), D F on the right
from apcom import *
X0,X1,Z0,Z1,H=-7.0,7.4,-1.42,1.42,2.12;ROWX=[4.9-i*.8 for i in range(12)]
PW=M('flat',0xeff0ee,.42);PC=M('flat',0xe2e4e2,.45);BIN_=M('flat',0xf4f4f2,.55);SE1=M('leat',0x1c3350,.5);SE2=M('leat',0x16293e,.5);SEH=M('flat',0xdfe4e6,.9);SHL=M('flat',0xb9bfc3,.4);TRAYm=M('flat',0xd3d7d9,.35);BLT=M('clot',0x4c545c,.8);CRP=M('clot',0x2c3d50,.95);CRPa=M('clot',0x36495e,.95)
# half section of the wall from the floor to the bin: (z,y)
W=[(1.20,0),(1.30,.22),(1.375,.55),(1.40,.85),(1.375,1.15),(1.29,1.42),(1.17,1.60)]
def wz(y):
    for (a,b),(c,d) in zip(W,W[1:]):
        if y<=d:return a+(c-a)*(y-b)/(d-b)
    return W[-1][0]
def strip(x0,x1,ys,s,m=PW):
    P=[(wz(y),y) for y in ys];U=0
    V=[];F=[]
    for z,y in P:V+=[(x0,y,s*z),(x1,y,s*z)]
    for i in range(len(P)-1):
        a=2*i;q=[(a,a+1,a+3),(a,a+3,a+2)];F+=[t if s<0 else t[::-1] for t in q]
    add(np.array(V,float),np.array(F),m,ang=60)
WY0,WY1=.86,1.24;WW=.125
def window(x,s,shade):
    ym=(WY0+WY1)/2;hh=(WY1-WY0)/2;N=24
    def ring(a,b,o,p=3.2):
        R=[]
        for k in range(N):
            t=2*pi*k/N;c,q=math.cos(t),math.sin(t);u=a*abs(c)**(2/p)*(1 if c>0 else -1);v=b*abs(q)**(2/p)*(1 if q>0 else -1);y=ym+v;R.append((x+u,y,s*(wz(y)+o)))
        return R
    # square hole -> rounded frame -> reveal -> pane
    sq=[]
    for k in range(N):
        t=2*pi*k/N;c,q=math.cos(t),math.sin(t);f=1/max(abs(c),abs(q));y=ym+q*f*(hh+.072);sq.append((x+c*f*.202,y,s*(wz(y)-.004)))
    RS=[sq,ring(.165,hh+.03,-.012),ring(.150,hh+.012,-.012),ring(WW,hh-.012,.075)];V=[p for r in RS for p in r];F=[]
    for r in range(3):
        for k in range(N):a=r*N+k;b=r*N+(k+1)%N;q=[(a,b,b+N),(a,b+N,a+N)];F+=[t if s<0 else t[::-1] for t in q]
    add(np.array(V,float),np.array(F),PC,ang=40)
    P=RS[3];c=(x,ym,s*(wz(ym)+.075));gl=[c]+P;F=[(0,1+k,1+(k+1)%N) for k in range(N)];F=[t if s<0 else t[::-1] for t in F];add(np.array(gl,float),np.array(F),GLS)
    if shade:   # blind, partly down
        y1=ym+hh-.01;y0=y1-shade*(2*hh-.03);z=s*(wz(ym)+.045);q=[(x-WW-.02,y0,z),(x+WW+.02,y0,z),(x+WW+.02,y1,z),(x-WW-.02,y1,z)];quad(q if s<0 else q[::-1],BIN_);box(.14,.014,.012,PC,x,y0+.012,s*(wz(ym)+.04),.003)
    area((x,ym,s*(wz(ym)+.12)),.25,.38,70*(1-.85*(shade or 0)),(1,1,1),(0,-.15,-s),1)
def seat(x,z,o,n):
    """one seat of a pair, sitting towards +x; o=+1 has its outer arm at +z"""
    with at(x,0,z,pi/2):
        loft([(.40,.44,.08,.30),(.45,.47,.09,.34),(.45,.48,.09,.41),(.41,.44,.09,.445)],SE1,0,0,.02,4)
        R=[(.43,.12,.05,.36),(.45,.13,.055,.60),(.45,.12,.055,.86),(.43,.10,.045,.95)]
        def lean(P):P=P.copy();return P
        n0=len(OBJ) if 'OBJ' in globals() else 0
        with at(0,0,-.17,0,1,-.13):
            loft(R,SE1,0,-.02,0,4);loft([(.24,.08,.035,.93),(.285,.105,.045,.96),(.285,.10,.045,1.11),(.25,.07,.03,1.145)],SE1,0,-.02,-.005,4);loft([(.225,.112,.046,1.015),(.235,.114,.05,1.03),(.235,.108,.05,1.115),(.215,.082,.034,1.152)],SEH,0,-.02,-.005,4);[box(.006,.44,.006,SE2,q*.13,.64,.064,0) for q in(-1,1)]
            # its back: hard shell, table, pocket with the magazine and the safety card
            box(.42,.62,.02,SHL,0,.62,-.066,.008);box(.36,.235,.018,TRAYm,0,.775,-.083,.008);box(.05,.02,.012,GRD,0,.905,-.092,.003);box(.36,.20,.022,SE2,0,.47,-.082,.006);pic('mgz' if n%3 else 'sfc',.15,0,-.07,.535,-.0785,pi,-.04);pic('sfc',.13,0,.09,.525,-.0775,pi,-.04)
        # belt lying on the cushion
        [box(.17,.004,.045,BLT,q*.12,.452,-.02,0,r=(0,q*.35,q*-.03)) for q in(-1,1)];box(.05,.012,.045,SSm,.03,.458,.02,.003)
def pair(x,s,n):
    for i,z in enumerate((.52,1.01)):seat(x,s*z,s,n*2+i)
    for z in(.275,.765,1.255):
        box(.42,.045,.05,GRD,x+.02,.635,s*z,.014);z<1.2 and box(.05,.22,.035,GRD,x-.13,.51,s*z,.006)
    [box(.05,.30,.05,SSd_,x+a,.15,s*z,.004) for a in(-.14,.16) for z in(.36,1.10)];box(.38,.035,.95,SSd_,x+.01,.31,s*.76,.004)
with grp(0):
    fl(X0,X1,-1.21,1.21,0,CRP,1);fl(-4.45,5.55,-.25,.25,.0015,CRPa,1);[(box(9.9,.004,.014,E_(0x9fe8ff,0,1.0),.55,.003,q*.262,0)) for q in(-1,1)];fl(5.62,X1,-1.2,1.2,.002,M('vinl',0x59636b,.35));fl(X0,-5.9,-1.2,1.2,.002,M('vinl',0x59636b,.35))
    YS=[y for _,y in W]
    for s in(-1,1):
        # walls: solid at the ends, windows down the rows
        lo=[0,.22,.55,.75];mid=[.80,.85,1.15,1.30]
        xe=[5.5]+[x-.4 for x in ROWX]   # segment borders
        strip(-7,5.5,[0,.22,.55,WY0-.06],s);strip(-7,5.5,[WY1+.06,1.42,1.60],s)
        for i,x in enumerate(ROWX):
            a,b=x+.11-.19,x+.11+.19;c=x-.40+.11;d=x+.40+.11
            strip(c if i<11 else -7,a,[WY0-.06,.85,1.05,1.15,WY1+.06],s);strip(b,d if i else 5.5,[WY0-.06,.85,1.05,1.15,WY1+.06],s)
            window(x+.11,s,[0,0,.45,0,0,1,0,.3,0,0,.6,0][(i*5+(s>0)*4)%12]);i<11 and box(.004,1.40,.01,PC,x-.29,.80,s*1.372,0) if 0 else None
        if s>0:strip(5.5,X1,YS,s)
        else:strip(5.5,6.05,YS,s);strip(6.95,X1,YS,s)
        # side ledge, bins with a door to each row and a half
        flat(-4.5,5.5,min(s*.60,s*1.18),max(s*.60,s*1.18),1.60,-1,PC)
        CS=[(.60,1.60),(.585,1.64),(.60,1.80),(.70,1.95),(.80,2.0)]
        for i in range(8):
            a=-4.5+i*1.25;V=[];F=[]
            for z,y in CS:V+=[(a+.002,y,s*z),(a+1.248,y,s*z)]
            for k in range(4):q=[(2*k,2*k+1,2*k+3),(2*k,2*k+3,2*k+2)];F+=[t if s>0 else t[::-1] for t in q]
            F+=[f[::-1] for f in F];add(np.array(V,float),np.array(F),BIN_,ang=50);box(.14,.022,.012,SHL,a+.625,1.672,s*.588,.004)
        surf(lambda u,v,s=s:(-4.5+10*u,1.60+.45*v,s*(.62+.25*v)),1,1,SHL,two=1)
        bx(-4.5,5.5,1.985,2.0,min(s*.80,s*.66),max(s*.80,s*.66),LMN,0);area((.5,2.01,s*.72),9.9,.05,42,(1,.97,.93),(0,1,-1.1*s));bx(-4.5,5.5,1.60,1.606,min(s*1.17,s*1.13),max(s*1.17,s*1.13),LMN,0);area((.5,1.585,s*1.13),9.9,.03,13,(1,.97,.93),(0,-1,.5*s))
        for i,x in enumerate(ROWX):
            pair(x,s,i);pic('psu',.42,0,x-.12,1.5985,s*.86,pi/2*0,pi/2,0,rough=.4);pic(('rl' if s<0 else 'rr')+str(i+1),.15,0,x,1.632,s*.583,0 if s<0 else pi,.0,rough=.4);[lathe([(.0,-.012),(.012,-.010),(.018,0)],LG,x-.12+q*.12,1.598,s*1.03,10) for q in(-1,1)]
    # ceiling
    surf(lambda u,v:(X0+14.4*u,2.0+.12*math.sin(pi*v),.82-1.64*v),2,10,PW,two=1);bx(5.5,X1,1.6,2.02,-1.2,-.8,PW,0) if 0 else None
    for a,b in((5.5,X1),(X0,-4.5)):
        for s in(-1,1):surf(lambda u,v,s=s:(a+(b-a)*u,1.60+.40*v,s*(1.17-.36*v)),1,2,PW,two=1)
    [ (bx(x-.22,x+.22,2.10,2.106,-.14,.14,LMN,0),area((x,2.08,0),.4,.25,16,(1,.97,.92))) for x in(6.5,-6.45,-5.2)]
    # bulkheads at the front: closets with the doorway between them
    for s in(-1,1):
        a,b=sorted((s*.42,s*1.36));bx(5.52,5.62,0,2.13,a,b,PW,.004);bx(5.505,5.52,0,.9,a,b,M('hino',0x7a5a3c,.4),.002);bx(5.50,5.53,0,1.98,min(s*.42,s*.40),max(s*.42,s*.40),SSm,.002)
        a,b=sorted((s*.44,s*1.36));bx(-4.62,-4.52,0,2.13,a,b,PW,.004)
    bx(5.50,5.62,1.98,2.12,-.44,.44,PW,.002);pic('exit',.26,0,5.495,2.035,0,-pi/2,e=(0,1.4));pic('exit',.26,0,-4.50,2.03,0,pi/2,e=(0,1.4));bx(-4.62,-4.50,1.97,2.12,-.44,.44,PW,.002)
    pic('mark',.26,0,5.4985,1.42,.88,-pi/2,rough=.35);pic('mgz',.0001,.0001,0,-1,0) if 0 else None
    for s in(-1,1):   # screens on the bulkhead
        bx(5.475,5.505,1.10,1.40,s*.88-.26,s*.88+.26,BLK,.006) if s<0 else None
    pic('dig1',.0001,.0001,0,-1,0) if 0 else None
    # forward door on the left, open to the bridge
    [bx(x-.05,x+.05,0,1.98,-1.44,-1.18,SSm,.01) for x in(6.0,7.0)];bx(5.95,7.05,1.90,2.02,-1.44,-1.0,PW,.01);bx(6.05,6.95,0,.02,-1.5,-1.18,SSm,.004);pic('drp',.26,0,5.633,1.45,-.95,pi/2);pic('exit',.24,0,6.5,1.955,-.995,0,e=(0,1.4))
    # galley opposite, cockpit door
    GAL=M('stel',0xb9bec2,.35,.8);bx(5.66,7.1,0,2.02,.92,1.38,PW,.004)
    for i in range(3):
        x=5.92+i*.46;bx(x-.20,x+.20,.05,.92,.895,.925,GAL,.01);bx(x-.09,x+.09,.80,.835,.885,.90,GRD,.004);bx(x-.20,x+.20,1.42,1.92,.895,.925,GAL,.008);bx(x-.03,x+.03,1.62,1.66,.880,.90,RED if i==1 else GRD,.003)
    bx(5.68,7.08,.94,1.40,.93,.95,GRD,0);bx(5.68,7.08,.93,.95,.80,1.36,SSm,.004);[(lathe([(0,0),(.055,0),(.06,.16),(.045,.20),(0,.20)],SSm,5.9+i*.17,.95,.88,14)) for i in range(3)];[cyl(.03,.026,.07,WPL,6.55+(i%4)*.08,.985,.86+.08*(i//4),10,0) for i in range(8)]
    bx(7.30,7.4,0,2.1,-1.3,1.3,PW,.002);bx(7.27,7.30,.03,1.88,-.34,.34,PC,.008);cyl(.012,.012,.14,SSm,7.25,1.0,.26,8,0);bx(7.262,7.27,1.52,1.56,-.02,.02,BLK,0)
    with at(7.26,0,-.92,-pi/2):bx(-.22,.22,.44,.50,0,.06,SE2,.01) if 0 else None;box(.42,.05,.34,SE2,0,.46,.17,.02);box(.42,.62,.06,SE2,0,.86,.03,.02);box(.27,.16,.07,SE1,0,1.30,.035,.02);[box(.035,.55,.004,BLT,q*.10,.80,.064,0) for q in(-1,1)]
    # the back: lavatories both sides, galley at the end
    for s in(-1,1):
        a,b=sorted((s*.44,s*1.36));bx(-5.9,-4.62,0,2.08,a,b,PW,.003);f=s*.44-s*.012;bx(-5.62,-4.92,.03,1.92,min(f,f-s*.012),max(f,f-s*.012),PC,.004);pic('lav',.17,0,-5.27,1.50,f-s*.014,pi if s>0 else 0,rough=.4);box(.05,.016,.01,E_(0x50ff90,0,2),-5.02,1.04,f-s*.017,.002);bx(-5.06,-4.98,.96,1.02,min(f-s*.012,f-s*.024),max(f-s*.012,f-s*.024),SSm,.003)
    bx(-7,-6.55,0,2.05,-1.3,1.3,PW,.002)
    for i in range(5):
        z=-.96+i*.48;bx(-6.555,-6.525,.05,.92,z-.21,z+.21,GAL,.01);bx(-6.535,-6.515,.80,.835,z-.09,z+.09,GRD,.004);bx(-6.555,-6.525,1.42,1.95,z-.21,z+.21,GAL,.008)
    bx(-6.58,-6.54,.94,1.40,-1.2,1.2,GRD,0);bx(-6.9,-6.40,.93,.95,-1.2,1.2,SSm,.004)
    # the end of the bridge, seen through the open door
    BRG=M('flat',0xb9c1c6,.5);fl(6.0,7.0,-4.4,-1.42,-.01,M('clot',0x44505c,.95),1);wallZ(-4.4,-1.42,0,2.1,6.0,1,BRG);wallZ(-4.4,-1.42,0,2.1,7.0,-1,BRG);flat(6,7,-4.4,-1.42,2.1,-1,WHm);wallX(6,7,0,2.1,-4.4,1,NAVY);slot(6.4,6.6,-4.2,-1.7,2.1,14)
OB=[(5.45,5.68,-1.5,-.40),(5.45,5.68,.40,1.5),(5.6,7.5,.78,1.5),(6.95,7.5,-1.5,-.6),(-4.65,-4.5,-1.5,-.42),(-4.65,-4.5,.42,1.5),(-5.95,-4.5,-1.5,-.42),(-5.95,-4.5,.42,1.5)]
STAND=dict(rect=(-6.3,7.15,-1.15,1.15),obst=OB,extra=[(6.5,-1.6),(6.5,-3)]+[(x,z) for x in ROWX for z in(-1.01,-.52,.52,1.01)]);PROBE=(.5,1.5,0);BOUNDS=(-4.5,0,-1.35,5.5,H,1.35)
VIEWS={'a':((5.3,1.62,0),(-2,1.15,0)),'b':((1.7,1.18,-1.0),(4.2,1.12,-1.25)),'c':((6.9,1.6,-.3),(4,1.3,.2)),'d':((-4.3,1.62,0),(3,1.15,0)),'e':((3.6,1.5,.0),(6.6,1.3,-.6)),'f':((-3.9,1.6,.1),(-6.5,1.3,0))}
