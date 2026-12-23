# the car park under the police station (z -2..14, the ramp up to the street beyond): cast concrete, painted bays, pipes under the slab
from deco import *
X0,X1,Z0,Z1,H=-8.0,8.0,-2.0,14.0,3.2
C1=M('conc',0x9c9a94,.8);C2=M('conc',0x8a8985,.62);CF=M('conc',0x87867f,.38);CJ=M('flat',0x4c4b48,.9);NVY=M('plas',0x3f4f6c,.7);WHL=M('flat',0xdedcd2,.7);YEL=M('flat',0xe0b428,.5);RDp=M('flat',0xa82a22,.4);PVC=M('flat',0xbdbcb4,.5);RUB=M('flat',0x1c1c1c,.8);GAL=M('stel',0xaab0b2,.45,.7);STL=M('flat',0x8c9496,.42)
def pan(ax,a,b,y0,y1,c,s,sp=1.8,holes=1):   # joints of the formwork and the round tie holes
    n=max(1,round((b-a)/sp));L=(b-a)/n
    for i in range(1,n):p=a+i*L;(bx(p-.006,p+.006,y0,y1,*sorted((c,c+s*.003)),CJ,0) if ax=='x' else bx(*sorted((c,c+s*.003)),y0,y1,p-.006,p+.006,CJ,0))
    for i in range(n):
        for u in(.22,.78):
            for y in(1.35,2.45):
                p=a+(i+u)*L;q=(p,y,c+s*.0035) if ax=='x' else (c+s*.0035,y,p);cyl(.016,.016,.003,CJ,*q,10,0,r=(pi/2,0,0) if ax=='x' else (0,0,pi/2))
def hz(x0,x1,y0,y1,z0,z1,n,ax='y'):   # black and yellow bars
    for i in range(n):
        a,b=i/n,(i+1)/n;m=RUB if i%2 else YEL
        bx(x0,x1,y0+(y1-y0)*a,y0+(y1-y0)*b,z0,z1,m,0) if ax=='y' else bx(x0+(x1-x0)*a,x0+(x1-x0)*b,y0,y1,z0,z1,m,0)
def batten(x,z,on=1,e=78,L=1.25):   # a tube fitting hung under the slab
    box(L,.05,.13,WPL,x,H-.42,z,.006);prism([(-.065,0),(.065,0),(.03,.03),(-.03,.03)],L,WPL,x,H-.395,z,pi/2) if 0 else None
    for q in(-1,1):cyl(.004,.004,.40,GAL,x+q*L*.38,H-.20,z,5,0)
    for q in(-1,1):cyl(.0135,.0135,L-.08,E_(0xf6faff,0,7) if on else M('flat',0xd8dcdc,.3),x,H-.462,z+q*.035,8,0,(0,0,pi/2));[box(.03,.04,.10,WPL,x+s*(L/2-.015),H-.455,z,.003) for s in(-1,1)] if q>0 else None
    if on:area((x,H-.482,z),L-.1,.09,e,(.94,.98,1))
def pipe(P,r,m,cl=1.5):
    tube(P,r,m,10,1)
    (xa,ya,za),(xb,yb,zb)=P[0],P[-1];L=math.dist(P[0],P[-1]);n=int(L/cl)
    for i in range(n):
        t=(i+.5)/n;x,y,z=xa+(xb-xa)*t,ya+(yb-ya)*t,za+(zb-za)*t;al=abs(zb-za)>abs(xb-xa);cyl(r*1.22,r*1.22,.03,GAL,x,y,z,10,0,(pi/2,0,0) if al else (0,0,pi/2));cyl(.004,.004,H-y-r,GAL,x,(H+y+r)/2,z,5,0)
def cone(x,z):
    box(.36,.03,.36,RUB,x,.015,z,.01);lathe([(.135,.03),(.12,.06),(.026,.68),(.018,.70),(0,.70)],M('flat',0xd8461c,.5),x,0,z,18);lathe([(.0905,.26),(.0655,.40)],WPL,x,0,z,18);lathe([(.0555,.45),(.0375,.56)],WPL,x,0,z,18)
with grp(0):
    flat(X0,X1,Z0,Z1,0,1,CF);flat(X0,X1,Z0,Z1,H,-1,C2)
    # floor: saw-cut joints, a drain channel, paint
    for x in(-2.6,2.6):bx(x-.004,x+.004,0,.0022,Z0,Z1,CJ,0)
    for z in(3,9):bx(X0,X1,0,.0022,z-.004,z+.004,CJ,0)
    bx(-2.2,2.2,.0,.006,13.40,13.62,GAL,.001);[bx(-2.18+i*.05,-2.15+i*.05,.004,.0075,13.42,13.60,RUB,0) for i in range(88)]
    for a,b,n in((.6,5.1,'n1'),(6.6,11.1,'n2')):
        for x in(-6.3,-4.1):flat(x-.05,x+.05,a,b,.003,1,WHL)
        flat(-6.35,-4.05,a-.05,a+.05,.0032,1,WHL);pic(n,.42,0,-3.72,.004,(a+b)/2,pi/2,-pi/2,rough=.7)
        for x in(-5.75,-4.65):loft([(.52,.15,.03,0),(.50,.12,.03,.09),(.46,.08,.03,.105)],RUB,x,0,a+.55,3);[box(.06,.012,.09,YEL,x+q*.15,.098,a+.55,.002,r=(0,0,0)) for q in(-1,1)]
    pic('arr',.62,0,-.9,.004,10.9,0,-pi/2,rough=.7);pic('arr',.62,0,.95,.004,6.0,pi,-pi/2,rough=.7);pic('stop',1.05,0,.0,.004,.9,pi,-pi/2,rough=.7) if 0 else None
    for z0 in np.arange(-1.6,13.2,.9):flat(6.62,6.70,z0,z0+.55,.003,1,M('flat',0x4f9a72,.7))   # the walkway along the right wall
    [box(.60,.0015,.42,M('flat',c,.22),x,.0012,z,0) for x,z,c in()]
    # walls
    for a,b in((X0,4.89),(6.11,X1)):wallX(a,b,0,H,Z0,1,C1)
    wallX(4.89,6.11,2.40,H,Z0,1,C1);pan('x',X0,4.89,0,H,Z0,1);wallZ(Z0,Z1,0,H,X0,1,C1);wallZ(Z0,Z1,0,H,X1,-1,C1);pan('z',Z0,Z1,0,H,X0,1);pan('z',Z0,Z1,0,H,X1,-1)
    for a,b in((X0,-2.2),(2.2,X1)):wallX(a,b,0,H,Z1,-1,C1);pan('x',a,b,0,H,Z1,-1)
    for a,b in((X0,4.80),(6.20,X1)):bx(a,b,0,.90,Z0,Z0+.004,NVY,0);bx(a,b,.90,.96,Z0,Z0+.0045,WHL,0)
    for x,s in((X0,1),(X1,-1)):bx(*sorted((x,x+s*.004)),0,.90,Z0,Z1,NVY,0);bx(*sorted((x,x+s*.0045)),.90,.96,Z0,Z1,WHL,0)
    for a,b in((X0,-2.2),(2.2,X1)):bx(a,b,0,.90,Z1-.004,Z1,NVY,0);bx(a,b,.90,.96,Z1-.0045,Z1,WHL,0)
    # beams and columns
    for z in(3,9):bx(X0,X1,H-.42 if 0 else H-.36,H,z-.2,z+.2,C1,.012)
    for x in(-2.6,2.6):bx(x-.17,x+.17,H-.30,H,Z0,Z1,C1,.012)
    for i,x in enumerate((-2.6,2.6)):
        for j,z in enumerate((3,9)):
            bx(x-.25,x+.25,0,H-.3,z-.25,z+.25,C1,.018);pic('col%d'%((i+j)%2),.30,0,x,1.72,z+.2535,rough=.8);pic('col%d'%((i+j)%2),.30,0,x-.2535 if i else x+.2535,1.72,z,-pi/2 if i else pi/2,rough=.8)
            for sx in(-1,1):
                for sz in(-1,1):   # rubber corner guards
                    for k in range(8):y=.08+k*.115;m=RUB if k%2 else YEL;bx(*sorted((x+sx*.262,x+sx*.18)),y,y+.115,*sorted((z+sz*.262,z+sz*.249)),m,0);bx(*sorted((x+sx*.262,x+sx*.249)),y,y+.115,*sorted((z+sz*.249,z+sz*.18)),m,0)
    # under the slab: supply duct, sprinkler main with drops, drains, cable tray
    bx(4.2,4.95,H-.66,H-.40,-1.6,13.6,GAL,.006);[bx(4.18,4.97,H-.68,H-.38,z-.02,z+.02,GAL,.003) for z in np.arange(-1,13.6,1.45)];[box(.36,.02,.36,WPL,4.57,H-.672,z,.004) or [box(.32,.004,.010,DG,4.57,H-.684,z-.14+k*.045,0) for k in range(7)] for z in(1.0,6.4,11.6)]
    pipe([(-1.35,H-.52,-1.9),(-1.35,H-.52,13.8)],.045,RDp);pipe([(-7.55,H-.45,-1.9),(-7.55,H-.45,13.8)],.075,PVC);pipe([(-7.28,H-.40,-1.9),(-7.28,H-.40,13.8)],.032,PVC);pipe([(-7.55,H-.45,5.9),(-7.9,H-.45,5.9)],.075,PVC,9);tube([(-7.86,0,5.9),(-7.86,H-.45,5.9)],.075,PVC,12,1)
    for z in(1.0,6.0,12.0):tube([(-1.35,H-.52,z),(-3.6,H-.52,z)],.02,RDp,8,1);tube([(-1.35,H-.52,z),(1.6,H-.52,z)],.02,RDp,8,1);[(cyl(.012,.012,.10,RDp,x,H-.57,z,8,0),lathe([(0,-.03),(.012,-.03),(.012,0)],BRA,x,H-.62,z,8),lathe([(0,-.036),(.024,-.036),(.024,-.032),(0,-.032)],BRA,x,H-.62,z,10)) for x in(-3.6,1.6)]
    for q in(0,.28):bx(6.9+q,6.92+q,H-.42,H-.36,-1.9,13.9,GAL,.001)
    [bx(6.9,7.2,H-.42,H-.41,z-.012,z+.012,GAL,0) for z in np.arange(-1.7,13.9,.45)];[tube([(6.96+k*.045,H-.395,-1.9),(6.97+k*.045,H-.39,6),(6.96+k*.045,H-.395,13.9)],.012,[BLK,M('flat',0x5a5e62,.6),M('flat',0x2a4a7a,.5)][k%3],5,2) for k in range(5)]
    # light: two rows, one tube flickered out
    for z in(-.6,5.0,7.0,11.4):
        for x in(-5.2,0.0,3.45 if 0 else 6.0):batten(x,z,not(x==6.0 and z==7.0))
    # left wall behind the cars: hose reel cabinet, extinguisher, notices
    bx(X0,X0+.02,.55,1.75,6.05,6.75,M('flat',0xb3231f,.38),.003);bx(X0+.02,X0+.026,.60,1.70,6.10,6.70,M('flat',0xbb2a24,.32),.002);pic('fire',.34,0,X0+.0285,1.33,6.40,pi/2,rough=.35);lathe([(0,0),(.05,0),(.055,.02),(.045,.05),(0,.055)],E_(0xff3020,0,2.2),X0+.02,1.90,6.40,16,(0,0,-pi/2));bx(X0+.026,X0+.05,1.0,1.10,6.62,6.66,SS,.004)
    for z in(12.6,):lathe([(0,0),(.075,0),(.08,.015),(.08,.40),(.06,.47),(.03,.50),(0,.50)],M('flat',0xb8201c,.25),X0+.13,.03,z,20);box(.05,.06,.03,BLK,X0+.13,.56,z,.004);tube([(X0+.13,.55,z+.02),(X0+.20,.50,z+.05),(X0+.22,.25,z+.06)],.010,BLK,6,4)
    pic('off',.95,0,X0+.006,1.75,2.85,pi/2,rough=.4);pic('off',.95,0,X0+.006,1.75,8.85,pi/2,rough=.4);pic('fwd',.44,0,X0+.006,1.72,11.6,pi/2,rough=.4)
    # right wall: steel rack with spare cones, tyres, folded signs; a tap with its hose; bicycles' rail
    for z in(2.0,3.4):[bx(X1-.36+q,X1-.33+q,0,1.75,z-.015,z+.015,STL,.002) for q in(0,.30)]
    for y in(.12,.72,1.30):bx(X1-.36,X1-.03,y,y+.025,1.98,3.42,STL,.002)
    for k in range(4):   # tyres standing in the rack
        with at(X1-.20,.145+.30 if 0 else .145+.29,2.22+k*.21,0):lathe([(.17,-.08),(.27,-.085),(.295,-.06),(.30,0),(.295,.06),(.27,.085),(.17,.08)],RUB,0,0,0,26,(pi/2,0,0));lathe([(.17,-.07),(.12,-.02),(0,-.02)][::-1],GAL,0,0,0,18,(pi/2,0,0))
    [box(.28,.24,.36,[M('flat',0x9a7a56,.85),M('flat',0x3c5a86,.45),M('flat',0x9a7a56,.85)][k],X1-.20,.87,2.25+k*.44,.006) for k in range(3)];[box(.24,.05,.30,[YEL,M('clot',0x2a4a7a,.9),M('clot',0x2a4a7a,.9)][k%3],X1-.20,1.355+.052*(k//2),2.3+(k%2)*.5,.012) for k in range(5)]
    [cone(X1-.24,4.05)]
    for k in range(4):lathe([(.135,.03),(.12,.06),(.026,.68)],M('flat',0xd8461c,.5),X1-.24,.075*(k+1),4.05,16);lathe([(.0905,.26),(.0655,.40)],WPL,X1-.24,.075*(k+1),4.05,16)
    pic('slow',.42,0,X1-.006,1.75,6.4,-pi/2,rough=.4);pic('safe',1.2,0,X1-.006,2.15,2.7,-pi/2,rough=.4);pic('off',.95,0,X1-.006,1.75,9.6,-pi/2,rough=.4)
    lathe([(.0,.0),(.03,0),(.03,.02),(0,.02)],GAL,X1,.75,7.6,12,(0,0,pi/2));tube([(X1-.02,.75,7.6),(X1-.09,.75,7.6),(X1-.10,.70,7.6)],.011,BRA,8,3);tube([(X1-.10,.70,7.6),(X1-.11,.30,7.62)]+[(X1-.16+.10*math.cos(t*.7)*.6,.06+.012*(t//9),7.70+.17*math.sin(t*.7)) for t in range(26)],.011,M('flat',0x2f6a48,.45),7,2)
    # far wall: board in its frame, conduits, junction box, door frame and its sign, a camera
    bx(1.46,3.34,.91,2.09,Z0,Z0+.03,ALU,.005);pic('nb',1.80,1.12,2.4,1.5,Z0+.0325,rough=.7);[tube([(x,H,Z0+.02),(x,y,Z0+.02)],.011,GAL,7,1) for x,y in((-6.4,1.55),(-6.34,1.55),(4.35,1.45))];box(.20,.26,.07,LG,-6.37,1.43,Z0+.036,.006);box(.07,.12,.03,WPL,4.35,1.39,Z0+.016,.004);box(.03,.04,.012,LG,4.35,1.39,Z0+.034,.002)
    for a,b,y0,y1 in((4.80,4.89,0,2.49),(6.11,6.20,0,2.49),(4.80,6.20,2.40,2.49)):bx(a,b,y0,y1,Z0-.02,Z0+.05,M('flat',0x4e5358,.45),.006)
    bx(5.18,5.82,2.60,2.84,Z0,Z0+.07,WPL,.006);pic('exit',.60,0,5.5,2.72,Z0+.0715,e=(0,2.4),rough=.4);area((5.5,2.72,Z0+.09),.6,.2,1.2,(.4,1,.6),(0,-.2,1))
    cone(4.36,Z0+.28) if 0 else None;dome(0,H-.36,3.0);dome(0,H-.36,9.0)
    for k in range(3):tube([(4.22+k*.09,0,Z0+.30-k*.02),(4.16+k*.10,1.78,Z0+.04)],.018,[YEL,RUB,YEL][k],8,1)
    for x,n in((-4.6,0),(-3.72,1)):   # lockers of the drivers
        for k in range(2):bx(x+k*.42,x+k*.42+.41,.0,1.80,Z0+.005,Z0+.36,STL,.004);bx(x+k*.42+.02,x+k*.42+.39,.08,1.77,Z0+.36,Z0+.372,M('flat',0xa9b1b3,.36),.003);[bx(x+k*.42+.12,x+k*.42+.29,1.55+i*.035,1.562+i*.035,Z0+.372,Z0+.375,DG,0) for i in range(4)];bx(x+k*.42+.32,x+k*.42+.35,.95,1.07,Z0+.372,Z0+.385,SS,.003)
    # the way up: lintel with the height bar, side walls, ribbed slope, daylight
    bx(-2.2,2.2,2.72,H,13.80,14.05,C1,.01);hz(-2.2,2.2,2.60,2.72,13.80,13.98,18,'x');pic('hgt',2.1,0,0,2.93,13.797,pi,rough=.4)
    for s in(-1,1):
        w=[(s*2.2,0,Z1),(s*2.2,0,18.6),(s*2.2,3.6,18.6),(s*2.2,3.6,Z1)];quad(w if s<0 else w[::-1],C1);quad([(s*2.196,.0,Z1),(s*2.196,2.45,18.5),(s*2.196,3.35,18.5),(s*2.196,.90,Z1)][::1 if s<0 else -1],NVY)
        [bx(*sorted((s*2.2,s*2.02)),0,.14,Z1-.05,Z1+.30,YEL,.01)]
        tube([(s*2.10,1.0,14.05),(s*2.10,3.3,18.3)],.02,SSd,8,1)
        for z in(13.2,):bx(*sorted((s*2.34,s*2.52)),0,1.0,z-.09,z+.09,YEL,.01);[bx(*sorted((s*2.335,s*2.525)),.2+k*.25,.32+k*.25,z-.095,z+.095,RUB,0) for k in range(3)]
    quad([(-2.2,0,Z1),(-2.2,2.5,18.6),(2.2,2.5,18.6),(2.2,0,Z1)],C2)
    for i in range(34):t=(i+.5)/34;y,z=2.5*t,Z1+4.6*t;box(4.2,.006,.05,CJ,0,y+.004,z,0,r=(-.498,0,0))
    quad([(-2.2,3.2,Z1),(2.2,3.2,Z1),(2.2,3.6,16.2),(-2.2,3.6,16.2)],C2)
    # a round mirror at the corner of the ramp, speaker
    lathe([(0,.055),(.12,.048),(.22,.026),(.30,.0)],MIR,2.95,2.28,Z1-.17,32,(-pi/2+.18,0,0));lathe([(.30,0),(.325,.006),(.325,-.02),(.30,-.03),(0,-.05)],M('flat',0xe06a1c,.4),2.95,2.28,Z1-.17,32,(-pi/2+.18,0,0));tube([(2.95,2.28,Z1-.12),(2.95,2.28,Z1)],.014,GAL,8,1)
    box(.20,.14,.12,WPL,-2.95,2.45,Z1-.06,.008);box(.16,.10,.004,DG,-2.95,2.45,Z1-.122,0)
# ---------------- the store room behind the steel door (x 3..8, z -9..-2) and the stair behind its last shelf
CTN=M('flat',0xa98a62,.88);CTN2=M('flat',0x9b7b55,.88);TAPE=M('flat',0xcbb084,.4);CTW=M('flat',0xd9d6cc,.7);SHG=M('flat',0x59665c,.45);BUL=E_(0xffe2b4,0,9)
def carton(x,y,z,w,h,d,ry=0,m=CTN):
    with at(x,y,z,ry):box(w,h,d,m,0,h/2,0,.003);box(.05,.0016,d+.001,TAPE,0,h+.0004,0,0);box(.05,.07,.0014,TAPE,0,h-.034,d/2+.0006,0);box(w*.4,h*.28,.001,M('flat',0x5a4a36,.8),-w*.18,h*.42,d/2+.0006,0) if w>.3 else None
def rack(x,z,face,rr):   # 1.5 m of steel shelving, its front towards face (+1/-1 along x)
    for q in(-.75,.75):
        for p in(-.25,.25):bx(x+p-.02,x+p+.02,0,2.2,z+q-.02,z+q+.02,SHG,.002)
    for q in(-1,1):tube([(x-.24,.15,z+q*.752),(x+.24,1.1,z+q*.752)],.006,SHG,5,1);tube([(x+.24,1.1,z+q*.752),(x-.24,2.05,z+q*.752)],.006,SHG,5,1)
    for i,y in enumerate((.10,.62,1.14,1.66,2.17)):
        bx(x-.27,x+.27,y,y+.028,z-.77,z+.77,SHG,.002)
        if i==4:continue
        u=z-.70
        while u<z+.36:
            k=rr.randrange(6);w=rr.uniform(.27,.42)
            if u+w>z+.74:break
            c=u+w/2;Y=y+.028
            if k<3:carton(x+face*.02,Y,c,w-.02,rr.uniform(.20,.40),.42,face*pi/2+rr.uniform(-.06,.06),[CTN,CTN2,CTW][rr.randrange(3)])
            elif k==3:crate(x,Y,c,.42,.22,w-.03,[M('flat',q,.5) for q in(0x3a6aa8,0x8c9496,0x4a7a58)][rr.randrange(3)])
            elif k==4:
                for j in range(int(w/.082)):box(.27,.31,.072,[M('flat',q,.6) for q in(0x2a3e66,0x34383c,0x6a2a2a,0x2a3e66)][(j+i)%4],x+face*.09,Y+.155,u+.04+j*.082,.003);box(.002,.12,.045,CTW,x+face*.2262,Y+.20,u+.04+j*.082,0)
            else:[lathe([(0,0),(.075,0),(.078,.01),(.078,.21),(.07,.225),(0,.225)],[M('flat',0xb8bcbc,.3),M('flat',0x3a5a7a,.4)][q],x+face*.1,Y,c-.08+q*.17,18) for q in range(2)]
            u+=w+.02
with grp(0):
    x0,x1,z0,z1,h=3.0,8.0,-9.0,-2.06,2.8;FL=M('conc',0x77766f,.55)
    flat(x0,x1,z0,z1,0,1,FL);flat(4.89,6.11,z1,Z0,0,1,FL);flat(x0,x1,z0,z1,h,-1,C2);wallX(x0,x1,0,h,z0,1,C1);wallZ(z0,z1,0,h,x0,1,C1);wallZ(-6.1,z1,0,h,x1,-1,C1);wallZ(z0,-7.6,0,h,x1,-1,C1);wallZ(-7.6,-6.1,2.24,h,x1,-1,C1)
    wallX(x0,4.89,0,h,z1,-1,C1);wallX(6.11,x1,0,h,z1,-1,C1);wallX(4.89,6.11,2.40,h,z1,-1,C1)
    pan('x',x0,x1,0,h,z0,1);pan('z',z0,z1,0,h,x0,1);pan('z',-6.1,z1,0,h,x1,-1)
    for a,b,c,e in((x0,x1,z0,z0+.06),(x0,x0+.06,z0,z1),(x1-.06,x1,-6.1,z1),(x1-.06,x1,z0,-7.6)):bx(a,b,0,.12,c,e,M('conc',0x6a6963,.8),.004)
    [bx(5.5-.6+k*.6-.004,5.5-.6+k*.6+.004,0,.002,z0,z1,CJ,0) for k in(1,)];bx(x0,x1,0,.002,-5.504,-5.496,CJ,0)
    # light, pipes, sprinkler, switch
    for z in(-3.9,-7.0):box(.13,.05,1.25,WPL,5.5,h-.03,z,.006);cyl(.0135,.0135,1.17,E_(0xfff0d8,0,6),5.5,h-.068,z,8,0,(pi/2,0,0));area((5.5,h-.085,z),.09,1.15,86,(1,.95,.87))
    pipe([(3.35,h-.12,z0),(3.35,h-.12,z1)],.05,PVC) if 0 else tube([(3.30,h-.13,z0),(3.30,h-.13,z1)],.05,PVC,10,1);tube([(3.45,h-.10,z0),(3.45,h-.10,z1)],.025,RDp,8,1);sprk(5.5,h,-5.5);tube([(4.45,h,z1-.02),(4.45,1.4,z1-.02)],.011,GAL,7,1);box(.07,.12,.03,WPL,4.45,1.34,z1-.016,.004)
    # shelves; the one at z -6.85 on the right is the game's (it moves), its place when open (-5.9..-4.4) stays free
    rack(3.35,-3.6,1,random.Random(3));rack(3.35,-5.4,1,random.Random(8));rack(3.35,-7.2,1,random.Random(12));rack(7.65,-3.6,-1,random.Random(21))
    bx(x1-.012,x1,2.22,2.26,-7.66,-6.04,GAL,.002);bx(x1-.05,x1-.01,.0,.012,-7.6,-4.35,GAL,.002)
    pic('keep',.52,0,5.5,2.02,z0+.0045,rough=.5)
    crate(4.55,0,-8.62,.60,.36,.42,M('flat',0x2f5fae,.45));crate(4.55,.365,-8.62,.60,.36,.42,M('flat',0x2f5fae,.45));carton(6.55,0,-8.64,.52,.36,.42,.06);carton(6.52,.362,-8.66,.42,.26,.36,-.08,CTW)
    with at(7.45,0,-8.55,-.4):   # a floor fan put away for the winter
        lathe([(0,0),(.19,0),(.195,.02),(.05,.05),(.02,.08)],RUB,0,0,0,22);cyl(.014,.014,.72,GAL,0,.42,0,10);cyl(.05,.045,.14,RUB,0,.90,-.07,16,.01,(pi/2,0,0));[lathe([(q-.003,0),(q+.003,0),(q+.003,.006),(q-.003,.006)],GAL,0,.90,.05+.03*(1-(q/.26)**2),30,(pi/2,0,0)) for q in(.05,.10,.15,.20,.26)];[tube([(.03*math.cos(a),.90+.03*math.sin(a),.085),(.26*math.cos(a),.90+.26*math.sin(a),.05)],.0022,GAL,4,1) for a in np.arange(0,2*pi,pi/8)]
    # the stair down: eight treads between cast walls, a caged bulb, a rail
    ya,xb=-1.75,11.5
    for i in range(8):bx(8.0 if i==0 else 8.44+(i-1)*.32,8.44+i*.32,-.18*i-.18,-.18*i,-7.6,-6.1,C2,.006);bx(8.40+i*.32,8.44+i*.32,-.18*i-.002,-.18*i+.003,-7.6,-6.1,GAL,.001)
    flat(8.0+.44+7*.32,xb,-7.6,-6.1,-1.44,1,C2);wallX(8.0,xb,ya,2.24,-7.6,1,C1);wallX(8.0,xb,ya,2.24,-6.1,-1,C1);wallZ(-7.6,-6.1,ya,2.24,xb,-1,C2);quad([(8.0,2.24,-7.6),(8.0,2.24,-6.1),(xb,1.0,-6.1),(xb,1.0,-7.6)],C2)
    tube([(8.1,.92,-6.18),(8.44,.90,-6.18),(xb,-.80,-6.18)],.018,SSd,8,1);lathe([(0,-.05),(.028,-.035),(.034,0),(.022,.035),(0,.04)],BUL,9.6,1.28,-7.50,14);cyl(.03,.03,.05,RUB,9.6,1.335,-7.50,12);area((9.6,1.22,-7.44),.10,.10,26,(1,.80,.50),(0,-.6,.8))
area((0,3.1,18.0),4.2,2.0,520,(1,1,1),(0,-.32,-1),1)
STAND=dict(rect=(-7.4,7.4,-1.4,13.4),obst=[(-6.2,-4.2,.7,5.0),(-6.2,-4.2,6.7,11.0)],extra=[(5.5,-1.7),(5.5,-2.9),(4.1,-3.4),(6.9,-3.0),(5.5,-5.4),(4.1,-6.6),(6.9,-5.6),(4.1,-8.5),(5.6,-8.5),(7.3,-7.2),(7.3,-6.4)])
PROBE=(.6,1.6,6.0);BOUNDS=(X0,0,Z0,X1,H,Z1)
VX={'f':((5.5,1.6,-2.4),(5.4,1.2,-9)),'g':((4.2,1.6,-8.4),(6.6,1.2,-2)),'h':((6.0,1.6,-6.7),(9,.6,-6.9))}
VIEWS={'a':((0,1.6,12),(0,1.35,-2)),'b':((-1.2,1.6,.2),(1.0,1.3,13)),'c':((3.8,1.6,2.2),(5.2,1.3,-2)),'d':((-3.2,1.6,12.4),(-7,1.1,4)),'e':((1.0,1.6,6),(8,1.1,2.4))}
VIEWS.update(VX)
