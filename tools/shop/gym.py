# the town gym: sprung floor, painted courts, a gallery round the hall, steel roof; z=+13.8 is the end with the doors
from deco import *
H=8.0;X0,X1,Z0,Z1=-8.8,8.8,-13.8,13.8;Y1=3.1;GY=4.6
WD_=[M('hino',c,.42) for c in(0xc4a273,0xbc9969,0xcbab7d,0xb69263)];TR=M('hino',0x977248,.4);WL=M('flat',0xdedad0,.8);WLd=M('flat',0xb9b4a8,.8);STW=M('flat',0xe2e4e2,.4);DGN=M('clot',0x22402f,.95);NV=M('leat',0x1f3e78,.5);TRS=M('flat',0xbfc5c8,.45,.2);DK_=M('flat',0xd4d3cd,.75)
LM=E_(0xfffaf4,0,7);TL=(1,.975,.93)
WZ=[-11.5+4.6*i for i in range(6)];W2=1.7;WY0,WY1=5.2,7.0
rr=random.Random(5)
# ------------------------------------------------------------ floor: strips of maple, lines painted on it
with grp(0):
    n=88;w=(X1-X0)/n
    for i in range(n):
        z=Z0-rr.random()*2.2
        while z<Z1:
            a,b=max(z,Z0),min(z+2.4,Z1);z+=2.4
            if b-a<.02:continue
            k=.93+rr.random()*.13;m=M('hino',tuple(min(1,c*k*q) for c,q in zip((.815,.682,.480),(1,1+rr.uniform(-.015,.015),1+rr.uniform(-.04,.04)))),.27);x=X0+i*w;t=TS['hino'];u0,v0=rr.random(),rr.random()
            e=.0012;quad([(x-e,0,b+e),(x+w+e,0,b+e),(x+w+e,0,a-e),(x-e,0,a-e)],m,[(u0,v0),(u0,v0+w/t) ,(u0+(b-a)/t,v0+w/t),(u0+(b-a)/t,v0)])
WHT_,BLU_,YEL_,RDK=[M('flat',c,.3) for c in(0xf2f2ee,0x2a5cba,0xe2b828,0x8a4a3a)]
def ln(x0,z0,x1,z1,m,y,w=.05):
    if x0==x1:P=(x0-w/2,x0+w/2,min(z0,z1)-w/2,max(z0,z1)+w/2)
    else:P=(min(x0,x1)-w/2,max(x0,x1)+w/2,z0-w/2,z0+w/2)
    L_=max(P[1]-P[0],P[3]-P[2]);k=max(1,round(L_/4))
    for i in range(k):
        if P[1]-P[0]>P[3]-P[2]:a,b=P[0]+(P[1]-P[0])*i/k,P[0]+(P[1]-P[0])*(i+1)/k;flat(a,b,P[2],P[3],y,1,m)
        else:a,b=P[2]+(P[3]-P[2])*i/k,P[2]+(P[3]-P[2])*(i+1)/k;flat(P[0],P[1],a,b,y,1,m)
def rc(x0,x1,z0,z1,m,y,w=.05):ln(x0,z0,x1,z0,m,y,w);ln(x0,z1,x1,z1,m,y,w);ln(x0,z0,x0,z1,m,y,w);ln(x1,z0,x1,z1,m,y,w)
def arc(cx,cz,r,a0,a1,m,y,w=.05,n=28):
    for i in range(n):
        a,b=[a0+(a1-a0)*(i+q)/n for q in(0,1)];p=lambda t,R:(cx+R*math.cos(t),y,cz+R*math.sin(t));quad([p(a,r-w/2),p(b,r-w/2),p(b,r+w/2),p(a,r+w/2)],m,[(0,0),(.1,0),(.1,.1),(0,.1)])
with grp(0):
    for s in(-1,1):
        for i in range(3):flat(-2.45,2.45,*sorted((s*(13-5.8*i/3),s*(13-5.8*(i+1)/3))),.003,1,RDK)
        rc(-2.45,2.45,*sorted((s*7.2,s*13)),WHT_,.0062);arc(0,s*7.2,1.8,0 if s<0 else pi,pi if s<0 else 2*pi,WHT_,.0062)
        arc(0,s*12,6.75,pi+.0 if s>0 else 0,2*pi if s>0 else pi,WHT_,.0062,.05,56);[ln(q*6.75,s*12,q*6.75,s*13,WHT_,.0062) for q in(-1,1)];arc(0,s*12,1.25,pi if s>0 else 0,2*pi if s>0 else pi,WHT_,.0062,.05,18)
        for q in(-1,1):[ln(q*2.45,s*z,q*2.62,s*z,WHT_,.0062) for z in(8.2,9.05,9.9,10.8)]
    flat(-1.78,1.78,-.0,.0,.003,1,RDK) if 0 else None
    for i in range(32):a,b=2*pi*i/32,2*pi*(i+1)/32;quad([(0,.003,0),(1.8*math.cos(b),.003,1.8*math.sin(b)),(1.8*math.cos(a),.003,1.8*math.sin(a))]+[(0,.003,0)],RDK,[(0,0),(.1,0),(.1,.1),(0,.1)])
    rc(-7,7,-13,13,WHT_,.0062);ln(-7,0,7,0,WHT_,.0062);arc(0,0,1.8,0,2*pi,WHT_,.0064,.05,40)
    rc(-4.5,4.5,-9,9,BLU_,.0048);[ln(-4.5,z,4.5,z,BLU_,.0048) for z in(-3,3)];rc(-5,5,-8,8,YEL_,.0042,.04)
    for x in(-4.9,4.9):cyl(.075,.075,.006,BRS,x,.003,0,16,0)
# ------------------------------------------------------------ walls
def board(ax,c,a,b,s,y0,y1,step=1.2):
    """timber panels with a shadow gap, two heights"""
    k=max(1,round((b-a)/step));f=wallX if ax=='x' else wallZ;f(a,b,y0,y1,c,s,M('flat',0x2c2018,.8));ys=[y0,y0+(y1-y0)*.56,y1]
    for i in range(k):
        for j in range(2):
            p,q=a+(b-a)*i/k+.006,a+(b-a)*(i+1)/k-.006;h=ys[j+1]-ys[j]-.012;m=WD_[(i*3+j*2+int(abs(c)))%4];d=.018;v=((p+q)/2,(ys[j]+ys[j+1])/2,c+s*d/2);box(*((q-p,h,d) if ax=='x' else (d,h,q-p)),m,*(v if ax=='x' else v[::-1]),0,'y')
def upper(ax,c,a,b,s,holes=()):
    f=wallX if ax=='x' else wallZ;cuts=sorted([a,b]+[v for h in holes for v in h])
    f(a,b,Y1,WY0 if holes else H,c,s,WL)
    if holes:
        f(a,b,WY1,H,c,s,WL);e=a
        for p,q in holes:f(e,p,WY0,WY1,c,s,WL);e=q
        f(e,b,WY0,WY1,c,s,WL)
    k=round((b-a)/1.8)
    for i in range(1,k):
        q=a+(b-a)*i/k;ii=any(p-.1<q<r+.1 for p,r in holes)
        for y0,y1 in(((Y1,WY0),(WY1,H)) if ii else ((Y1,H),)):f(q-.004,q+.004,y0,y1,c+s*.002,s,WLd)
    for y in(4.35,) if holes else(4.3,5.5,6.7):f(a,b,y-.004,y+.004,c+s*.002,s,WLd)
with grp(0):
    for x,s in((X0,1),(X1,-1)):
        board('z',x,Z0,Z1,s,.10,Y1);upper('z',x,Z0,Z1,s,[(z-W2,z+W2) for z in WZ if abs(z)<13.8-W2+.01 or 1])
        box(.03,.10,Z1-Z0,BLK,x+s*.015,.05,0,0);box(.045,.05,Z1-Z0,TR,x+s*.022,Y1+.02,0,.003,'z')
        for z in WZ:   # window: frame, mullions, sill, curtains pulled to the sides (the frosted pane is live)
            for y,h in((WY0,.05),(WY1,.05)):box(.07,h,2*W2+.05,STW,x-s*.02,y,z,.003)
            for q in(-1,-.333,.333,1):box(.07,WY1-WY0,.045,STW,x-s*.02,(WY0+WY1)/2,z+q*W2,.003)
            box(.05,.03,2*W2,STW,x-s*.02,6.35,z,.002);tube([(x+s*.14,WY1+.12,z-W2-.35),(x+s*.14,WY1+.12,z+W2+.35)],.013,ALU,6,1)
            for q in(-1,1):
                def cur(u,v,q=q,z=z,x=x,s=s):w_=.10*(1-.25*math.sin(v*pi));return(x+s*(.13+.035*math.sin(u*40+z)),WY1+.10-v*2.05,z+q*(W2+.30-u*.52*(1-.45*math.sin(v*pi)**4)))
                surf(cur,22,3,DGN,(.6,2),1)
    for z,s in((Z0,1),(Z1,-1)):
        if s>0:board('x',z,X0,X1,s,.10,Y1)
        else:board('x',z,X0,-7.62,s,.10,Y1,1.0);board('x',z,-5.38,X1,s,.10,Y1);board('x',z,-7.62,-5.38,s,2.56,Y1)
        upper('x',z,X0,X1,s);box(X1-X0,.05,.045,TR,0,Y1+.02,z+s*.022,.003,'x')
        for a,b in(((X0,X1),) if s>0 else ((X0,-7.62),(-5.38,X1))):box(b-a,.10,.03,BLK,(a+b)/2,.05,z+s*.015,0)
        for i in range(6):   # mats behind the basket
            loft([(.985,.985,.03,0),(.985,.985,.03,.06),(.93,.93,.03,.085)],NV,-2.5+i,1.02,z+s*.018,3,0,(0,1),rx=s*pi/2);loft([(.985,.985,.03,0),(.985,.985,.03,.06),(.93,.93,.03,.085)],NV,-2.5+i,2.02,z+s*.018,3,0,(0,1),rx=s*pi/2)
    # low grilles for the air, sockets
    for x,s in((X0,1),(X1,-1)):
        for z in(-9.2,-4.6,0,4.6,9.2):
            box(.02,.34,1.3,STW,x+s*.026,.30,z,.002);[box(.012,.012,1.2,LG,x+s*.041,.17+i*.028,z,0) for i in range(10)]
# ------------------------------------------------------------ gallery
with grp(0):
    for s in(-1,1):
        x=s*8.25;bx(min(s*8.8,s*7.7),max(s*8.8,s*7.7),GY-.16,GY,Z0,Z1,M('flat',0xcfccc4,.7),0);box(.05,.22,Z1-Z0,STW,s*7.69,GY-.08,0,.003)
        for i in range(19):   # brackets
            z=-13.5+i*1.5
            if i%3==1:prism([(0,0),(.95,0),(.95,-.10),(.10,-.75),(0,-.75)],.05,STW,s*8.8,GY-.16,z,0 if s<0 else pi)
            box(.04,1.06,.04,STW,s*7.73,GY+.53,z,.003)
        for y,r in((1.08,.022),(.10,.012),(.96,.010)):tube([(s*7.73,GY+y,Z0),(s*7.73,GY+y,Z1)],r,STW,6,1)
        for i in range(184):box(.012,.86,.012,STW,s*7.73,GY+.53,Z0+.08+i*.15,0)
        for i,z in enumerate((-8.4,-2.6,3.4,9.0)):pic(['bn0','bn1','bn2','bn3'][(i+(s>0)*2)%4],3.5,0,s*7.700,GY+.56,z,-s*pi/2,rough=.9)
# ------------------------------------------------------------ roof
with grp(0):
    flat(X0,X1,Z0,Z1,H,-1,DK_)
    for i in range(46):bx(X0,X1,H-.045,H,Z0+.3+i*.6,Z0+.42+i*.6,DK_,0)
    for x in(-7.2,-4.8,-2.4,0,2.4,4.8,7.2):bx(x-.035,x+.035,H-.14,H-.045,Z0,Z1,TRS,0)
    for z in WZ:
        for y,r in((7.80,.05),(7.02,.045)):tube([(X0,y,z),(X1,y,z)],r,TRS,8,1)
        for i in range(22):a,b=X0+i*.8,X0+(i+1)*.8;tube([(a,7.80 if i%2 else 7.02,z),(b,7.02 if i%2 else 7.80,z)],.022,TRS,5,1)
        for s in(-1,1):box(.03,1.1,.24,TRS,s*8.77,7.42,z,.003)
    for x in(-3.2,3.2):tube([(x,7.02,WZ[0]),(x,7.02,WZ[-1])],.03,TRS,6,1)
    for z in(-9.2,-4.6,0,4.6,9.2):
        for x in(-5.5,0,5.5):   # high-bay lamps
            lathe([(0,.16),(.10,.16),(.11,.02),(.13,0),(.255,-.10),(.262,-.115),(.25,-.115),(.12,-.01)],M('flat',0x4a4f54,.4,.6),x,7.02,z,18);lathe([(.249,-.108),(0,-.108)],LM,x,7.02,z,18);[box(.004,.10,.19,M('flat',0x4a4f54,.4,.6),x+.06*(i-2.5)*.6,7.22,z,0) for i in range(6)];tube([(x,7.24,z),(x,H-.1,z)],.008,DG,5,1);area((x,6.88,z),.46,.46,190,TL)
    for s in(-1,1):   # air ducts with their outlets
        lathe([(.27,Z0+.4),(.27,Z1-.4)],M('stel',0xc4c8ca,.34,.9),s*6.9,7.42,0,16,(pi/2,0,0))
        for i in range(13):lathe([(.278,-.012),(.278,.012)],M('stel',0xb4b8ba,.4,.9),s*6.9,7.42,-12+i*2,16,(pi/2,0,0))
        for z in(-10,-6,-2,2,6,10):lathe([(.12,0),(.14,-.10),(.10,-.10),(.09,-.02)],WPL,s*6.9-s*.12,7.2,z,12,(0,0,-s*.5))
    tube([(-7.4,6.80,.0),(7.4,6.80,.0)],.11,M('clot',0x2c5c46,.95),8,1);[box(.03,.35,.03,DG,x,6.98,0,0) for x in(-6.5,-3,0,3,6.5)]   # rolled dividing net
    for s in(-1,1):
        with at(s*6.2,6.2,Z0+.28,s*-.35,1,.3):box(.42,.72,.34,BLK,0,0,0,.012);lathe([(.15,0),(.15,.006),(.05,.0)],DG,0,-.14,.172,16,(pi/2,0,0))
# ------------------------------------------------------------ baskets on arms from the end walls
def hoop(s):
    F=M('flat',0x4a5056,.4,.3);OR=M('flat',0xd8481c,.3)
    with at(0,0,s*12,0 if s>0 else pi):
        for x in(-.62,.62):
            tube([(x,3.75,1.78),(x,3.78,.42)],.032,F,8,1);tube([(x,2.75,1.78),(x,3.12,.42)],.032,F,8,1);tube([(x,2.75,1.78),(x,3.76,.95)],.022,F,6,1);box(.16,1.35,.02,F,x,3.25,1.765,.003);box(.05,.9,.04,F,x,3.45,.42,.003)
        for y,z in((3.77,.6),(3.77,1.3),(3.02,.8)):tube([(-.62,y,z),(.62,y,z)],.02,F,6,1)
        tube([(-.62,3.76,1.5),(.62,3.78,.45)],.012,F,5,1)
        quad([(.88,2.94,.345),(-.88,2.94,.345),(-.88,3.96,.345),(.88,3.96,.345)],GLS);quad([(-.88,2.94,.375),(.88,2.94,.375),(.88,3.96,.375),(-.88,3.96,.375)],GLS)
        W_=M('flat',0xf4f4f2,.4)
        for a in((1.80,.05,0,3.955),(1.80,.05,0,2.945)):box(a[0],a[1],.045,W_,a[2],a[3],.36,.003)
        for x in(-.875,.875):box(.05,1.0,.045,W_,x,3.45,.36,.003)
        for a in((.59,.045,0,3.55),(.59,.045,0,3.10)):box(a[0],a[1],.006,W_,a[2],a[3],.340,0)
        for x in(-.275,.275):box(.045,.41,.006,W_,x,3.325,.340,0)
        loft([(1.86,.09,.03,0),(1.86,.09,.03,.10)],NV,0,2.875,.36,3)
        lathe([(.225+.0115*math.cos(q),.0115*math.sin(q)) for q in np.linspace(0,2*pi,7)[::-1]],OR,0,3.05,0,24);prism([(-.11,.215),(.11,.215),(.15,.335),(-.15,.335)],.012,OR,0,3.035,0,0,rx=pi/2) if 0 else box(.20,.012,.125,OR,0,3.045,.28,.002);box(.24,.16,.02,OR,0,3.02,.335,.003);tube([(-.08,2.96,.33),(-.06,3.04,.235)],.008,OR,5,1);tube([(.08,2.96,.33),(.06,3.04,.235)],.008,OR,5,1)
        NT=M('clot',0xf2f0ea,.9);n=12;R_=[.222,.185,.15,.135,.142];Y=[3.04,2.93,2.82,2.72,2.62]
        for i in range(n):
            for d in(-1,1):tube([(R_[j]*math.cos((i+d*j*.5)*2*pi/n),Y[j],R_[j]*math.sin((i+d*j*.5)*2*pi/n)) for j in range(5)],.0042,NT,3,1,False)
with grp(0):hoop(1);hoop(-1)
# ------------------------------------------------------------ along the sides: benches, balls, bags
def ball(x,y,z,k,r=.12,ry=0):
    m,sm=[(M('leat',0xc0561e,.55),BLK),(M('leat',0xe8c62c,.5),M('flat',0x2450a8,.5)),(M('leat',0xf0eee6,.5),LG)][k]
    with at(x,y,z,ry,1,ry*.7,ry*1.3):
        lathe([(r*math.sin(q),-r*math.cos(q)) for q in np.linspace(0,pi,9)],m,0,0,0,14)
        for rx,rz in((0,0),(pi/2,0),(0,pi/2)):lathe([(r*1.001,-.0035),(r*1.012,0),(r*1.001,.0035)],sm,0,0,0,20,(rx,0,rz))
def bench(x,z,L=3.9):
    with at(x,0,z):
        for i in range(3):box(.115,.032,L,WD_[i],-.125+i*.125,.434,0,.004,'z')
        for q in(-L/2+.35,0,L/2-.35):box(.36,.035,.04,DG,0,.40,q,.003);[box(.04,.39,.04,DG,a,.195,q,.003) for a in(-.15,.15)];box(.36,.03,.03,DG,0,.10,q,.002)
def bag(x,z,c,ry,y=.45):
    m=M('clot',c,.9)
    with at(x,y,z,ry):loft([(.20,.42,.07,0),(.25,.50,.09,.06),(.25,.50,.10,.17),(.17,.42,.07,.25),(.05,.38,.02,.275)],m,0,0,0,4,ang=60);[tube([(q*.10,.20,-.13),(q*.09,.33,-.07),(q*.09,.33,.07),(q*.10,.20,.13)],.011,BLK,5,2) for q in(-1,1)]
def bottle(x,y,z,c):lathe([(0,0),(.034,0),(.036,.006),(.036,.17),(.022,.20),(.022,.225),(0,.226)],M('flat',c,.25),x,y,z,12)
def towel(x,z,c,ry):
    with at(x,.452,z,ry):loft([(.30,.22,.03,0),(.31,.23,.03,.012),(.30,.22,.03,.028),(.28,.20,.03,.034)],M('clot',c,.98),0,0,0,3,ang=70)
def cage(x,z,ks):
    with at(x,0,z):
        for a in(-.33,.33):
            for b in(-.42,.42):box(.028,.86,.028,CH,a,.53,b,.002);cyl(.035,.035,.03,BLK,a,.04,b,12,0,r=(0,0,pi/2))
        for y in(.14,.95):[box(.68,.026,.026,CH,0,y,b,.002) for b in(-.42,.42)];[box(.026,.026,.86,CH,a,y,0,.002) for a in(-.33,.33)]
        for i in range(1,8):[box(.006,.80,.006,CH,a,.54,-.42+i*.105,0) for a in(-.33,.33)]
        for i in range(1,6):[box(.006,.80,.006,CH,-.33+i*.11,.54,b,0) for b in(-.42,.42)]
        box(.64,.012,.82,LG,0,.145,0,0);i=0
        for y in(.275,.49,.70,.89):
            for a in(-.165,.165):
                for b in(-.27,0,.27):
                    if y>.8 and (a<0)==(b<.1):continue
                    if y<.4 and a*(1 if x<0 else -1)<0:continue
                    ball(a+rr.uniform(-.03,.03),y+rr.uniform(-.015,.015),b+rr.uniform(-.02,.02),ks[i%len(ks)],.12 if ks[i%len(ks)]==0 else .105,rr.uniform(0,3));i+=1
with grp(0):
    for s in(-1,1):
        for z in(-8.6,-4.3,0,4.3,8.2):bench(s*8.3,z)
    cage(-8.36,10.72,[0,0,0]);cage(8.36,-10.72,[1,1,2])
    bag(-8.32,-7.9,0x1c2c50,.2);bag(-8.3,3.4,0x8e2424,-.15);bag(8.3,-3.4,0x23262b,.1);bag(8.32,7.2,0x2c5a3c,-.2);bag(-8.32,-1.0,0x3c4046,.1,.0) if 0 else None
    towel(-8.3,-7.1,0xf0eee8,.2);towel(8.28,-2.6,0x5a86b4,-.2);towel(8.28,.6,0xe8e2d6,.1)
    for x,z,c in((-8.24,-6.7,0x3a86c8),(-8.32,4.2,0xe8e8e8),(8.25,-2.0,0x1f2a38),(8.3,8.0,0xd84a2a),(8.24,1.1,0x48b0a0)):bottle(x,.45,z,c)
# ------------------------------------------------------------ the end with the doors: doors, desk, notices
with grp(0):
    with at(-6.5,0,Z1,pi):
        DR=M('flat',0x4c6272,.4,.15);box(2.24,.06,.10,STW,0,2.53,.02,.003);[box(.06,2.53,.10,STW,q*1.09,1.265,.02,.003) for q in(-1,1)]
        for q in(-1,1):
            box(1.045,2.49,.04,DR,q*.528,1.25,.012,.003);box(.30,.62,.012,BLK,q*.62,1.72,.034,.002);box(.25,.57,.006,BLKg,q*.62,1.72,.041,0)
            box(.94,.26,.004,SSr,q*.528,.15,.034,0);tube([(q*.16,1.03,.04),(q*.16,1.03,.10),(q*.92,1.03,.10),(q*.92,1.03,.04)],.016,SSr,8,1);box(.09,.14,.03,SSr,q*.14,1.03,.045,.004)
            box(.24,.07,.05,LG,q*.66,2.42,.055,.004);tube([(q*.66,2.42,.08),(q*.40,2.44,.16),(q*.22,2.50,.05)],.010,LG,5,1)
        box(.006,2.48,.044,BLK,0,1.25,.013,0)
        box(.96,.34,.09,WPL,0,2.86,.045,.006);pic('hijo',.93,.31,0,2.86,.0915,rough=.3,e=(0,1.9))
        bx(-1.0,1.0,0,.010,.14,1.0,M('clot',0x3a3e42,.95),.002)
    for n,w,x,y in(('kimari',.62,-4.6,1.72),('yotei',.92,-3.65,1.72)):frame(n,w,x,y,Z1-.018,pi,ALU,.02,0)
    frame('asa',.60,3.55,1.72,Z1-.018,pi,ALU,.02,0)
    with at(4.55,0,Z1-.018,pi):   # AED, extinguisher
        box(.42,.46,.17,WPL,0,1.32,.085,.012);pic('aed',.30,.375,0,1.32,.1712,rough=.4);cyl(.03,.03,.03,RED,0,1.60,.10,12,.004)
    with at(5.12,0,Z1-.018,pi):lathe([(0,0),(.075,0),(.08,.01),(.08,.38),(.06,.44),(.025,.47),(.025,.50),(0,.505)],RED,0,.05,.12,18);tube([(.02,.54,.12),(.09,.52,.14),(.095,.25,.18)],.011,BLK,6,3);box(.03,.03,.14,BLK,0,.56,.15,.004);pic('shoka',.13,0,0,.98,.004,rough=.5)
    # the desk
    with at(7.2,0,12.9):
        box(2.6,.94,.62,M('flat',0x3a2c20,.7),0,.49,.02,.002)
        for i in range(29):box(.062,.86,.02,WD_[(i*5)%4],-1.26+i*.09,.52,-.302,.003,'y')
        for q in(-1,1):box(.03,.98,.70,TR,q*1.30,.49,0,.003,'y')
        box(2.60,.06,.04,BLK,0,.03,-.29,0);box(2.70,.045,.80,M('conc',0xe6e3dc,.3),0,1.0225,0,.006);box(2.56,.012,.006,E_(0xfff0d0,0,4),0,.985,-.375,0);area((0,.97,-.36),2.5,.03,10,(1,.9,.7),(0,-1,-.2))
        with at(.62,1.045,.10,pi+.35):box(.20,.012,.15,DG,0,.006,-.02,.003);box(.04,.14,.02,DG,0,.08,-.03,.003);box(.50,.31,.022,BLK,0,.29,0,.004);box(.48,.285,.003,E_(0xb8d4f0,0,1.1),0,.292,.0125,0)
        with at(.55,1.045,.22,pi):box(.40,.016,.13,BLK,0,.010,0,.004)
        with at(-.75,1.045,-.18,pi-.15):pic('ryokin',.24,0,0,.175,.012,0,-.12);box(.27,.35,.006,CLR,0,.175,.006,0,r=(-.12,0,0));box(.27,.012,.10,CLR,0,.006,.0,.002)
        with at(-.18,1.045,-.12,.1):box(.32,.012,.23,M('leat',0x2a3c5c,.6),0,.006,0,.002);box(.21,.004,.297,PAP,0,.014,0,0,r=(0,pi/2,0));cyl(.004,.004,.14,BLK,.05,.02,.02,6,0,r=(pi/2,.3,0))
        cyl(.035,.032,.10,DG,.22,1.095,-.08,14);[cyl(.0035,.0035,.14,[RED,BLU,BLK][i],.22+(i-1)*.012,1.135,-.08+(i%2)*.012,6,0,r=(.12*(i-1),0,.1*(i-1))) for i in range(3)]
        lathe([(0,0),(.036,0),(.038,.005),(.038,.13),(.012,.15),(.012,.18)],WPL,-1.05,1.045,-.12,14);box(.012,.012,.06,WPL,-1.05,1.235,-.145,.002);tub(1.02,1.045,-.10,.26,.10,.19,M('flat',0xe8b62c,.4))
    with at(7.2,2.62,12.75,pi):
        box(1.85,.44,.10,DG,0,0,0,.006);pic('uke',1.80,.394,0,0,.0515,rough=.25,e=(0,1.1))
        for q in(-1,1):tube([(q*.7,.22,0),(q*.7,3.0,0)],.008,DG,5,1)
    # shelf behind it: files, cups won long ago
    with at(7.2,0,Z1-.018,pi):
        for y in(1.55,1.95):box(2.5,.03,.20,TR,0,y,.10,.003,'x');[box(.02,.14,.16,DG,q*1.1,y-.08,.08,.002) for q in(-1,1)]
        x=-1.2
        while x<.1:
            w=rr.uniform(.035,.07);h=rr.uniform(.26,.31);box(w-.002,h,.17,M('flat',rr.choice([0x2a4a8a,0x3a7a56,0xb03a30,0xe4e2da,0x4a4e54,0xd8a83a]),.5),x+w/2,1.565+h/2,.10,.002);x+=w
        for i,(x,h) in enumerate(((.35,.24),(.62,.30),(.92,.22),(-.9,.28),(-.5,.22),(-.1,.32),(.3,.25))):
            y=1.565 if i<3 else 1.965;box(.09,.06,.09,BLK if i%2 else DK,x,y+.03,.10,.003);lathe([(.03,0),(.012,.02),(.010,h*.30),(.02,h*.36),(.05,h*.55),(.056,h*.85),(.05,h*.85),(.03,h*.5)],[BRS,CH][i%3==2],x,y+.06,.10,16);[tube([(x+q*.045,y+.06+h*.5,.10),(x+q*.085,y+.06+h*.6,.10),(x+q*.054,y+.06+h*.8,.10)],.004,[BRS,CH][i%3==2],5,2) for q in(-1,1)]
    # frames of the live things: the scoreboard, the clock over the door wall
    with at(0,5.35,Z0,0):
        box(4.7,1.86,.14,M('flat',0x1b2a24,.5),0,0,.07,.01)
        for v in((4.78,.05,0,.94),(4.78,.05,0,-.94)):box(v[0],v[1],.18,ALU,v[2],v[3],.09,.004)
        for q in(-1,1):box(.05,1.9,.18,ALU,q*2.37,0,.09,.004)
    with at(0,5.35,Z1,pi):lathe([(.44,0),(.46,.02),(.46,.05),(.43,.06),(.42,.03)],ALU,0,0,0,32,(pi/2,0,0))
for x,s in((8.78,-1),(-8.78,1)):area((x,6.1,0),1.7,26.5,4500,(1,1,1),(s,-.35,0),1)
STAND=dict(rect=(-7.7,8.5,-13.4,13.4),obst=[(5.8,8.8,12.45,13.8)],extra=[(-6.5,12.6),(5.4,13),(-8.3,12.6),(8.3,-12.6),(-8.2,0),(8.2,0),(8.2,8),(-8.2,-8)])
PROBE=(0,2.6,0);BOUNDS=(X0,0,Z0,X1,H,Z1)
VIEWS={'a':((-6,1.6,12),(1,2.2,-6)),'b':((0,1.62,0),(0,2.4,-13)),'c':((5,1.6,-9),(-4,2.2,10)),'d':((3.6,1.6,9.6),(7.2,1.3,13.6)),'e':((-1.6,1.6,-8.6),(.2,3.1,-12.6)),'f':((-3,1.6,9.8),(-7,1.5,13.6))}
