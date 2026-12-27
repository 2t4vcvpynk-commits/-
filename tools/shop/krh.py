# 노을언덕, the hill above the street: a path along the old fortress wall (x -27..27), the city beyond -z, the slope with pines, a pavilion, a rooftop cafe and the painted village on +z
from krcom import *
X0,X1=-27,27;WZ=-3.2
STN_=[M('conc',c,.85) for c in(0xb3a589,0xa3967e,0xc0b49a,0x948870,0xaa9a7c,0xb8ad98)];CAPS=M('conc',0x8e877a,.85);GRS=M('clot',0x59663a,1);GRSd=M('clot',0x3e4a2c,1);PTH=[M('conc',c,.8) for c in(0xb0a898,0xa49c8c,0xbab2a2,0x9c9484)]
DECK=[M('wood',c,.7) for c in(0x8a6a4c,0x7c5e42,0x967556)];RAF=M('wood',0x6a3a2a,.6);TEAL=M('flat',0x2f7a68,.6);TILE=M('conc',0x4a4d52,.7);TILE2=M('conc',0x3b3e43,.7);WDK=M('wood',0x4a3424,.6)
rr=random.Random(4)
slope=lambda x,z:max(0,(z-2.75))*(.34+.05*math.sin(x*.35+1))+(.10*math.sin(x*1.3+z*.9)+.07*math.sin(x*2.7-z*1.7))*min(1,max(0,z-2.75))
def nogo(x,z):return(-9.7<x<-6.3 and 2.4<z<5.4) or (15.6<x<26.6 and z<8.4)
# ================================================================ path, slope, the foot of the wall
with grp(0):
    fl(X0-1,X1+1,-2.78,2.75,-.012,M('conc',0x5d584e,.9),1);x=X0-1
    z=-2.74
    while z<2.7:   # laid slabs
        d=rr.choice([.42,.52,.60]);d=min(d,2.74-z);x=X0-1+rr.uniform(-.4,0)
        while x<X1+1:w=rr.uniform(.5,1.05);box(w-.018,.03,d-.018,PTH[rr.randrange(4)],x+w/2,-.012+rr.uniform(-.003,.003),z+d/2,.006);x+=w
        z+=d
    for a,b in((X0-1,-9.7),(-6.3,15.6),(26.6,X1+1)):
        n=max(3,int((b-a)/.9));surf(lambda u,v:(a+(b-a)*u,slope(a+(b-a)*u,2.75+9.6*(1-v))-.01,2.75+9.6*(1-v)),n,11,GRS,(b-a,9.6),ang=60);bx(a,b,0,.13,2.70,2.84,CAPS,.01)
    surf(lambda u,v:(-9.7+3.4*u,slope(-9.7+3.4*u,5.4+6.95*(1-v))-.01,5.4+6.95*(1-v)),4,8,GRS,(3.4,7),ang=60)
    # tufts
    G3=[M('clot',c,1) for c in(0x66753c,0x4f5f34,0x7a8648,0x8a8450)]
    for i in range(620):
        x=rr.uniform(X0,X1);z=2.8+rr.random()**1.7*6
        if nogo(x,z):continue
        y=slope(x,z)-.02;h=rr.uniform(.10,.28);m=G3[rr.randrange(4)]
        for k in range(3):a=rr.uniform(0,6.28);d=np.array([math.cos(a),0,math.sin(a)]);t=np.array([rr.uniform(-.09,.09),h,rr.uniform(-.09,.09)]);p=np.array([x,y,z]);P=np.array([p-d*.022,p+d*.022,p+t]);add(P,np.array([(0,1,2),(2,1,0)]),m,N=np.tile(np.array([0,1.,0]),(2,3,1)))
    # beyond the wall
    surf(lambda u,v:(X0-2+58*u,-3.9-3.2*(1-v)-.25*math.sin(u*31)*(1-v),-9.5+5.95*v),40,5,GRSd,(58,6),ang=60)
# ================================================================ the fortress wall, a gap for the deck
DA,DB=6.0,13.4
def merlon(a,b):
    """one length of parapet with its three loopholes and tiled cap"""
    z0,z1=WZ-.42,WZ+.40;H=1.02;y=0
    r=0
    while y<H-.02:
        h=rr.choice([.17,.20,.23]);h=min(h,H-y);x=a-rr.uniform(0,.2)
        while x<b:
            w=rr.uniform(.24,.46);l,e=max(x,a),min(x+w,b)
            if e-l>.05:
                hole=any(abs((l+e)/2-(a+(b-a)*q))<.17 and .28<y<.52 for q in(.18,.5,.82))
                if not hole:box(e-l-.012,h-.012,.06,STN_[rr.randrange(6)],(l+e)/2,y+h/2,z1-.02+rr.uniform(-.008,.008),.008)
            x+=w
        y+=h
    bx(a+.01,b-.01,0,H,z0+.03,z1-.035,M('conc',0x4e483c,.95),0)
    bx(a-.03,b+.03,H,H+.07,z0-.05,z1+.05,CAPS,.01);prism([(-(z1-z0)/2-.10,0),((z1-z0)/2+.10,0),((z1-z0)/2+.06,.05),(0,.17),(-(z1-z0)/2-.06,.05)],b-a+.05,CAPS,(a+b)/2,H+.07,(z0+z1)/2,pi/2)
def outer(a,b):   # the tall face over the city side, seen from the deck
    y=-4.2
    bx(a,b,-4.4,0,WZ-.40,WZ-.34,M('conc',0x4e483c,.95),0)
    while y<1.0:
        h=rr.uniform(.30,.46)*(1 if y<-.6 else .6);h=min(h,1.02-y);x=a-rr.uniform(0,.3)
        while x<b:
            w=rr.uniform(.36,.80)*(1 if y<-.6 else .7);l,e=max(x,a),min(x+w,b);e-l>.05 and box(e-l-.016,h-.016,.07,STN_[rr.randrange(6)],(l+e)/2,y+h/2,WZ-.42+rr.uniform(-.012,.012),.012);x+=w
        y+=h
with grp(0):
    for a,b in((X0-1,DA),(DB,X1+1)):
        n=round((b-a)/2.75);w=(b-a)/n;[merlon(a+i*w+.09,a+(i+1)*w-.09) for i in range(n)];outer(a,b);bx(a,b,-.02,.02,WZ-.42,WZ+.44,CAPS,0)
        x=a+1.2
        while x<b-.5:   # the lights at its foot
            box(.34,.10,.12,DKM,x,-4.02,WZ-.95,.01);box(.30,.012,.08,E_(0xffc070,0,8),x,-3.965,WZ-.95,0);area((x,-3.9,WZ-.98),.5,.2,62,(1,.66,.30),(0,1,.24),0,2.2);x+=2.6
        x=a+1.5
        while x<b-.5:box(.18,.05,.04,E_(0xffcf8a,0,4),x,.10,WZ+.455,.004);area((x,.12,WZ+.50),.3,.04,5,(1,.75,.42),(0,.6,1));x+=2.75
    for q in(DA,DB):bx(q-.32,q+.32,-4.3,1.22,WZ-.50,WZ+.46,STN_[1],.03);bx(q-.40,q+.40,1.22,1.34,WZ-.58,WZ+.54,CAPS,.02)
# ================================================================ the deck with its rail of locks
with grp(0):
    ZD=-7.4
    for i in range(33):z=WZ+.40-(i+.5)*.14;box(DB-DA+.2,.03,.132,DECK[rr.randrange(3)],(DA+DB)/2,-.012,z,.004,'x')
    bx(DA-.1,DB+.1,-.35,-.03,ZD+.05,ZD+.2,WDK,.01);[bx(q-.08,q+.08,-4.5,-.03,ZD+.1,ZD+.26,WDK,.01) for q in(DA+.1,DB-.1,(DA+DB)/2)]
    # posts, hand rail, wire mesh
    for x,z in [(x,ZD+.12) for x in np.linspace(DA,DB,6)]+[(q,z) for q in(DA,DB) for z in(ZD+1.6,ZD+3.1)]:box(.09,1.12,.09,WDK,x,.56,z,.008);box(.12,.03,.12,DKM,x,1.13,z,.004)
    box(DB-DA+.1,.05,.14,WDK,(DA+DB)/2,1.10,ZD+.12,.01,'x');[box(.14,.05,3.9,WDK,q,1.10,ZD+2.0,.01,'z') for q in(DA,DB)]
    WM=M('flat',0x9aa0a2,.4,.6);[box(DB-DA,.006,.006,WM,(DA+DB)/2,y,ZD+.12,0) for y in np.arange(.12,1.05,.10)];[box(.006,.95,.006,WM,x,.56,ZD+.12,0) for x in np.arange(DA+.1,DB,.12)]
    for q in(DA,DB):[box(.006,.006,3.7,WM,q,y,ZD+2.0,0) for y in np.arange(.12,1.05,.15)];[box(.006,.95,.006,WM,q,.56,z,0) for z in np.arange(ZD+.3,WZ-.6,.18)]
    LC=[M('flat',c,.3,.2) for c in(0xd82a3a,0xf0a030,0xe85a9a,0x2a7ad0,0x2fa070,0xc8a040,0xe8e4dc,0x7a4ab0)]
    for i in range(230):
        x=rr.uniform(DA+.2,DB-.2);y=.16+rr.random()**.8*.80;s=rr.uniform(.030,.050);z=ZD+.12+rr.choice([.03,.045,.06]);t=rr.uniform(-.35,.35)
        if 9.0<x<10.4 and .55<y<1.0:continue
        box(s,s*.85,.018,LC[rr.randrange(8)],x,y,z,.003,r=(0,0,t));tube([(x-s*.28,y+s*.4,z),(x-s*.24,y+s*.95,z),(x+s*.24,y+s*.95,z),(x+s*.28,y+s*.4,z)],.0035,CH,4,1,False)
    for i in range(70):   # ribbons with wishes on the side rails
        q=rr.choice([DA,DB]);z=rr.uniform(ZD+.3,WZ-.7);y=rr.uniform(.45,1.05);L=rr.uniform(.16,.30);m=[M('clot',c,.9) for c in(0xf4f0e4,0xf0b8c0,0xb8d4f0,0xf4e0a0)][rr.randrange(4)];quad([(q+.02,y-L,z-.012),(q+.02,y-L,z+.012),(q+.02,y,z+.012),(q+.02,y,z-.012)],m);quad([(q+.02,y-L,z+.012),(q+.02,y-L,z-.012),(q+.02,y,z-.012),(q+.02,y,z+.012)],m)
    with at(DA+.55,0,WZ+.72,0):box(.44,1.25,.30,M('flat',0xff8a9a,.35),0,.70,0,.02);cyl(.04,.05,.1,DKM,0,.05,0,8);pic('h5',.38,0,0,1.05,.152,e=(0,1.1));[box(.05,.045,.012,LC[i%8],-.13+(i%4)*.088,.80-(i//4)*.10,.153,.003) for i in range(8)];box(.18,.10,.02,DKM,0,.42,.15,.006)
    pic('h6',.30,0,DA+.02,.80,WZ-.95,pi/2) if 0 else None
    # the coin telescope
    with at(DB-.75,0,ZD+.62,.25):lathe([(0,0),(.17,0),(.17,.03),(.05,.06),(.045,1.05),(.0,1.06)],M('flat',0x3a6a78,.4),0,0,0,16);box(.22,.20,.30,M('flat',0x3a6a78,.35),0,1.20,0,.05);[cyl(.045,.05,.20,DKM,q*.055,1.24,-.22,14,.004,r=(pi/2,0,0)) for q in(-1,1)];[cyl(.026,.03,.07,BLK,q*.045,1.24,.17,12,.004,r=(pi/2,0,0)) for q in(-1,1)]
    [garland((DA+.0,2.7,WZ),(DA,2.5,ZD+.12),.25,.45,8),garland((DB,2.7,WZ),(DB,2.5,ZD+.12),.25,.45,8)];[cyl(.022,.028,2.75,WDK,q,1.37,z,8,0) for q in(DA,DB) for z in(ZD+.12,WZ+.0)];garland((DA,2.5,ZD+.12),(DB,2.5,ZD+.12),.45,.45,22,lit=4)
with grp(0):
    for x in np.arange(DA+.7,DB,1.45):box(.16,.05,.05,DKM,x,.10,ZD+.20,.004);box(.12,.012,.04,E_(0xffcf8a,0,5),x,.072,ZD+.215,0);area((x,.10,ZD+.30),.3,.08,13,(1,.78,.48),(0,-.35,1))
    for q,s in((DA,1),(DB,-1)):[(box(.05,.05,.16,DKM,q+s*.08,.10,z,.004),area((q+s*.16,.10,z),.08,.3,11,(1,.78,.48),(s,-.35,0))) for z in(ZD+.9,ZD+2.3)]
    for x in(7.4,9.7,12.0):area((x,2.35,ZD+.5),.9,.5,30,(1,.80,.52),(0,-1,.05))
# ================================================================ benches, lamps, trees
def bench(x,z,ry):
    with at(x,0,z,ry):[box(1.7,.04,.10,DECK[i%3],0,.44,-.17+i*.115,.008,'x') for i in range(4)];[box(1.7,.10,.03,DECK[i%3],0,.60+i*.14,-.24-i*.03,.008,'x',r=(-.18,0,0)) for i in range(2)];[(box(.05,.42,.42,DKM,q,.21,.0,.01),box(.05,.42,.04,DKM,q,.62,-.26,.01,r=(-.18,0,0))) for q in(-.7,.7)]
def lamp(x,z,e=95):lathe([(0,0),(.11,0),(.11,.25),(.05,.32),(.042,2.9),(0,2.92)],DKM,x,0,z,12);lathe([(.05,2.88),(.13,2.94),(.16,3.18),(0,3.19)],E_(0xffd9a0,0,4),x,0,z,14);lathe([(.24,3.17),(.10,3.30),(0,3.36)],DKM,x,0,z,14);point((x,3.02,z),.10,e,(1,.78,.50))
BN=[(-13.6,1.75),(-3.4,1.75),(.2,1.75),(4.0,1.75),(-20.4,1.75)]
with grp(0):
    for x,z in BN:bench(x,z,pi)
    for x in(-23.2,-16.6,-10.6,-5.4,2.1,8.6,14.8):lamp(x,2.42)
    for x,z,h,s,pn in((-15.0,5.6,6.2,3,1),(-11.6,8.6,7.4,5,1),(-3.6,5.0,6.8,8,0),(1.2,7.6,7.2,11,1),(5.4,4.8,5.6,14,0),(9.6,7.4,7.0,17,1),(13.6,5.4,6.0,21,0),(26.6,9.6,7.0,24,1)):
        y=slope(x,z);tree(x,y,z,h,s,(0x37482a,0x2e3f26,0x44542e) if pn else (0xb8762c,0xc89038,0x9a5a28),1.8 if pn else 2.0,.15,820,pine=pn);cyl(.10,.10,.08,DKM,x+.5,y+.02,z-.9,10);area((x+.5,y+.12,z-.9),.16,.16,46,(1,.86,.55) if not pn else (.86,1,.70),(-.1,1,.28),0,1.5)
    for i in range(26):   # shrubs at the foot of the slope
        x=rr.uniform(X0+1,X1-1);z=rr.uniform(3.2,5)
        if nogo(x,z) or -10.6<x<-5.6:continue
        blob(rr.uniform(.22,.42),M('clot',[0x3f5230,0x55663a,0x7a5a34][i%3],1),x,slope(x,z)+.14,z,(1.3,.8,1),i,.35,9,6)
    # busker's things
    with at(-8.0+7.0,0,.9):pass
    with at(-1.75,0,2.15,pi):box(.42,.46,.28,BLK,.95,.24,0,.02);cyl(.14,.14,.01,DKM,.95,.26,.142,18,0,r=(pi/2,0,0));box(.36,.02,.01,LG,.95,.45,.142,0);loft([(.36,.95,.12,0),(.40,1.0,.14,.10)],BLK,-.95,0,.30,5);loft([(.34,.92,.11,.10),(.34,.92,.11,.102)],M('clot',0x7a1a2a,.9),-.95,0,.30,5);[box(.075,.003,.15,PRD([0x8ab88a,0xd8c08a,0xe0a878][i%3],.8),-.95+rr.uniform(-.1,.1),.105+i*.001,.30+rr.uniform(-.3,.3),0,r=(0,rr.uniform(0,3),0)) for i in range(7)]
    # signs
    with at(-24.6,0,1.9,2.5):[box(.09,2.1,.09,WDK,q*.62,1.05,0,.008) for q in(-1,1)];signbox('h1',1.5,0,1.75,.06,0,.75,.05,WDK,lamp=5)
    with at(3.6,0,-2.35,.0):[box(.05,.8,.05,DKM,q*.45,.4,0,.004) for q in(-1,1)];box(1.12,.74,.04,DKM,0,1.0,0,.006,r=(-.35,0,0));pic('h2',1.04,.68,0,1.007,.0235,0,-.35,e=(0,.35))
# ================================================================ the pavilion up its steps
with grp(0):
    steps(-9.0,-7.0,2.75,4.9,8,.16,PTH[0],'z');[bx(q-.12,q+.12,0,1.5,2.75,5.2,CAPS,.02) for q in(-9.2,-6.8)]
    PX_,PZ_,PY=-8.0,7.0,1.36;bx(PX_-2.1,PX_+2.1,PY-1.2,PY,PZ_-2.1,PZ_+2.1,CAPS,.02);bx(PX_-1.8,PX_+1.8,PY,PY+.28,PZ_-1.8,PZ_+1.8,WDK,.01)
    P4=[(a,b) for a in(-1.5,1.5) for b in(-1.5,1.5)]
    with at(PX_,PY+.28,PZ_):
        for a,b in P4:cyl(.13,.14,2.5,RAF,a,1.25,b,16,0);[bx(a-.42 if ax else a-.05,a+.42 if ax else a+.05,2.18,2.32,b-.05 if ax else b-.42,b+.05 if ax else b+.42,TEAL,.01) for ax in(0,1)]
        for q in(-1.5,1.5):
            box(3.2,.20,.14,TEAL,0,2.42,q,.01);box(.14,.20,3.2,TEAL,q,2.42,0,.01);box(3.2,.05,.15,M('flat',0xc8503a,.6),0,2.55,q,.004);box(.15,.05,3.2,M('flat',0xc8503a,.6),q,2.55,0,.004)
            [box(.10,.10,.155,M('flat',[0xe8c040,0xc8503a,0x4a8ad0][i%3],.6),-1.2+i*.40,2.42,q,.004) for i in range(7)];[box(.155,.10,.10,M('flat',[0xe8c040,0xc8503a,0x4a8ad0][i%3],.6),q,2.42,-1.2+i*.40,.004) for i in range(7)]
            if q>0:box(3.0,.06,.08,RAF,0,.52,q,.006);[box(.03,.5,.03,RAF,-1.3+i*.29,.25,q,0) for i in range(10)]
            box(.08,.06,3.0,RAF,q,.52,0,.006);[box(.03,.5,.03,RAF,q,.25,-1.3+i*.29,0) for i in range(10)]
        # roof: four curved slopes, corners lifted
        def hip(k):
            def f(u,v):
                t=2*u-1;r=2.65*(1-v)+.0;y=2.62+2.25*v**1.12+.30*(abs(t)**3)*(1-v)**2;x=t*r;p=[(x,r),(r,-x),(-x,-r),(-r,x)][k];return(p[0],y,p[1])
            return f
        for k in range(4):
            f=hip(k);surf(f,12,8,TILE,(5.3,3),ang=40);surf(lambda u,v:(lambda p:(p[0],p[1]-.10,p[2]))(f(1-u,v)),10,3,M('wood',0x4c3428,.7),(5,3),ang=40);surf(lambda u,v:(lambda p:(p[0],p[1]-.10*(1-v),p[2]))(f(u,0)),10,1,TILE2,(5,.1),ang=40)
            for i in range(1,16):
                u0=i/16;P=[]
                for v in np.linspace(0,1-abs(2*u0-1),6):
                    t=(2*u0-1)/max(1e-6,1-v) if v<1 else 0
                    if abs(t)>1.001:break
                    p=np.array(f((t+1)/2,v));P.append(p+np.array([0,.02,0]))
                len(P)>1 and tube(P,.045,TILE2,6,1)
            for i in range(17):p=f(i/16*.98+.01,0);cyl(.05,.05,.03,TILE2,p[0],p[1]-.02,p[2],8,0,r=(pi/2,[0,pi/2,0,pi/2][k],0))
            [ (lambda P:tube(P,.075,TILE2,8,1))([np.array(f(1,v))+np.array([0,.05,0]) for v in np.linspace(0,.97,7)]) ]
        lathe([(0,0),(.22,0),(.24,.10),(.10,.18),(.16,.30),(.05,.46),(0,.5)],TILE2,0,4.82,0,14);cyl(.16,.16,.22,E_(0xffd9a0,0,4),0,2.1,0,12,.02);point((0,1.9,0),.12,70,(1,.76,.46));[area((a*.6,2.62,b*.6),.3,.3,10,(1,.8,.5),(0,-1,0)) for a,b in P4]
    [ (cyl(.08,.08,.06,DKM,PX_+q*2.5,slope(PX_+q*2.5,5.3)+.03,5.3,10),area((PX_+q*2.5,slope(PX_+q*2.5,5.3)+.12,5.3),.16,.16,60,(1,.74,.42),(-q*.35,1,.35),0,1.5)) for q in(-1,1)]
# ================================================================ the cafe
CWH=M('plas',0xe9e2d6,.9);CWD=M('wood',0x8a6242,.55)
with grp(0):
    A,B,ZF,ZB=17.2,26.0,3.0,7.6;bx(15.6,26.6,0,.10,2.70,3.0,CAPS,.01);fl(15.6,26.6,2.9,8.4,.0,PTH[1])
    wallX(A,18.0,0,3.3,ZF,-1,CWH);wallX(25.4,B,0,3.3,ZF,-1,CWH);wallX(18.0,25.4,2.55,3.3,ZF,-1,CWH);wallX(18.0,21.4,0,1.02,ZF,-1,CWD);wallZ(ZF,ZB,0,3.3,A,-1,CWH);wallZ(ZF,ZB,0,3.3,B,1,CWH);bx(A-.15,B+.15,3.3,3.45,ZF-.35,ZB+.1,CAPS,.01)
    # the serving hatch
    bx(17.9,21.5,1.02,1.08,ZF-.32,ZF+.35,CWD,.01);[bx(x-.05,x+.05,1.05 if x<21.5 else 0,2.55,ZF-.05,ZF+.05,CWD,0) for x in(18.0,21.4,23.4,25.4)];bx(17.95,25.45,2.50,2.60,ZF-.06,ZF+.06,CWD,0);quad([(25.4,.1,ZF),(21.45,.1,ZF),(21.45,2.5,ZF),(25.4,2.5,ZF)],GLS)
    for i in range(12):   # striped awning over the hatch
        a=17.8+i*.32;m=M('clot',0xe88a5a if i%2 else 0xf6efe2,.85);quad([(a+.32,2.35,ZF-1.0),(a,2.35,ZF-1.0),(a,2.72,ZF-.02),(a+.32,2.72,ZF-.02)],m);quad([(a,2.344,ZF-1.0),(a+.32,2.344,ZF-1.0),(a+.32,2.714,ZF-.02),(a,2.714,ZF-.02)],m)
    fl(A,B,ZF,ZB,.012,M('hino',0x9a7650,.4));wallX(A,B,0,3.2,ZB-.1,-1,M('wtil',0xc4d0c4,.2));wallZ(ZF,ZB,0,3.2,A+.02,1,CWH);wallZ(ZF,ZB,0,3.2,B-.02,-1,CWH);flat(A,B,ZF,ZB,3.2,-1,WHm);frame('h4',.86,20.4,1.95,ZB-.1,pi,CWD,.03);frame('ps6',.7,24.0,1.75,ZB-.1,pi,CWD,.02)
    [bx(18.2,22.4,y,y+.03,ZB-.36,ZB-.1,CWD,.004) for y in(1.35,1.75)] if 0 else None;bx(18.0,22.6,0,.92,ZB-.75,ZB-.12,CWD,.01);bx(18.0,22.6,.92,.96,ZB-.78,ZB-.12,CAPS,.006)
    with at(19.2,.96,ZB-.45,pi):loft([(.72,.42,.05,0),(.72,.42,.05,.07)],BKM,0,0,0,4);loft([(.70,.32,.05,.07),(.70,.40,.07,.42),(.68,.38,.06,.46)],M('flat',0xd8dcd8,.2,.6),0,0,-.02,5);[lathe([(0,0),(.03,0),(.036,.055),(.033,.055),(.028,.006),(0,.006)],CER,-.28+i*.08,.46,-.02,12) for i in range(8)]
    [lathe([(0,0),(.05,0),(.055,.10),(.05,.13),(0,.135)],[M('flat',0xf0b030,.12),M('flat',0xd88a20,.12),M('flat',0xe8d8a0,.12)][i%3],20.6+i*.15,.96,ZB-.40,12) for i in range(9)]
    for x in(18.7,20.7,22.7,24.7):lathe([(.05,0),(.11,-.03),(.16,-.15),(.155,-.15),(.10,-.04),(0,-.02)],BRA,x,2.55,ZF+1.7,18);cyl(.004,.004,.65,BLK,x,2.87,ZF+1.7,6,0);lathe([(0,0),(.045,-.01),(.045,-.05),(0,-.06)],E_(0xffdca8,0,8),x,2.49,ZF+1.7,12);area((x,2.38,ZF+1.7),.14,.14,42,(1,.84,.62),(0,-1,0),0,2.6)
    area((21.6,2.9,ZF+.6),6.4,.8,120,(1,.84,.62),(0,-.5,-1))
    for x in(22.6,24.4):cyl(.32,.32,.04,CWD,x,.72,ZF+.9,20);cyl(.03,.03,.7,DKM,x,.36,ZF+.9,8,0);[(cyl(.17,.17,.05,LEAt,x+q*.5,.45,ZF+.9,14),cyl(.02,.02,.44,DKM,x+q*.5,.22,ZF+.9,6,0)) for q in(-1,1)]
    signbox('h3',2.6,23.4,2.94,ZF-.10,pi,1.05,.07,CWD,lamp=20)
    with at(19.0,1.08,ZF-.12,pi):pass
    lathe([(0,0),(.05,0),(.06,.16),(.0,.165)],M('flat',0xf0b030,.1),18.3,1.08,ZF-.10,14);[lathe([(0,0),(.028,0),(.038,.10),(.0,.105)],WPL,20.9+i*.0,1.08+i*.018,ZF-.08,12) for i in range(5)]
    # terrace
    for x,z in((17.4,.55),(20.3,.45),(23.4,.55)):
        cyl(.34,.34,.035,CWD,x,.72,z,22,.004);cyl(.028,.028,.70,DKM,x,.36,z,8,0);cyl(.22,.24,.02,DKM,x,.012,z,18,0);lathe([(0,0),(.045,0),(.05,.07),(.03,.10),(0,.10)],E_(0xffc070,0,3),x,.74,z,12);point((x,.92,z),.03,5,(1,.7,.35))
    [cyl(.025,.03,3.0,WDK,x,1.5,z,8,0) for x,z in((16.0,-.45),(26.4,-.45))];garland((16.0,3.0,-.45),(26.4,3.0,-.45),.4,.5,9);[garland((x,3.0,-.45),(x+1.3,3.3,ZF-.3),.25,.45,7,lit=1) for x in(16.0,18.6,21.2,23.8)]
    for x,z,k in((16.5,2.5,1),(25.9,2.5,0)):pot(x,z,1.3,k,int(x),.2)
# ================================================================ houses of the painted village
def house(x,z,w,d,h,y,wall,ry=0,roof=0,wins=2,door=0):
    with at(x,y,z,ry):
        bx(-w/2,w/2,-2.5,h,-d/2,d/2,wall,0)
        if roof:   # tiled gable, the ridge along x
            for q in(-1,1):
                f=lambda u,v:(-w/2-.35+(w+.7)*u,h+.95-(.95+.16)*(1-v)**.85-.0,q*(d/2+.35)*(1-v));g_=f if q>0 else (lambda u,v:f(1-u,v));surf(g_,6,5,TILE,(w,d),ang=40)
                for i in range(int(w/.26)+2):
                    u=(i+.2)/(int(w/.26)+2);tube([np.array(f(u,v))+np.array([0,.02,0]) for v in np.linspace(0,.96,5)],.045,TILE2,6,1)
            tube([(-w/2-.4,h+1.02,0),(0,h+.98,0),(w/2+.4,h+1.02,0)],.09,TILE2,8,4);[prism([(-d/2,0),(d/2,0),(0,.93)],.02,wall,q*w/2,h,0,pi/2) for q in(-1,1)]
        else:bx(-w/2-.1,w/2+.1,h,h+.16,-d/2-.1,d/2+.1,CAPS,.01);cyl(.42,.42,.72,M('flat',0xf0c838,.5),w*.22,h+.55,d*.12,18,.04)
        for i in range(wins):
            c=-w/2+w*(i+.5)/wins;pic(f'wn{(i*4+3)%7 if (i+int(x))%3 else 5}',.80,.9,c,h*.56,-d/2-.004,pi,e=(0,.85));[box(.88,.06,.08,CWD,c,h*.56+q*.47,-d/2-.02,.004) for q in(-1,1)];[box(.05,.98,.08,CWD,c+q*.42,h*.56,-d/2-.02,.004) for q in(-1,1)]
        area((0,h*.56,-d/2-.2),w*.6,.7,16,(1,.80,.50),(0,-.2,-1))
with grp(0):
    house(-24.4,5.6,4.0,3.2,2.7,.9,M('plas',0xe8c8b4,.9),0,1);house(-19.4,5.3,3.6,3.0,2.6,.8,M('plas',0xb4ccd4,.9),0,0);house(-24.6,9.6,4.4,3.2,2.7,3.0,M('plas',0xf0e2c0,.9),.06,1);house(-19.2,9.2,4.0,3.2,2.8,2.9,M('plas',0xdcb8b8,.9),-.05,1,3);house(-15.4,9.6,3.0,3.0,2.7,3.1,M('plas',0xc8d8bc,.9),0,0,1)
    bx(-26.8,-16.4,0,1.55,2.75,2.95,CWH,.01);bx(-26.9,-16.3,1.55,1.63,2.70,3.0,CAPS,.01);pic('mu0',2.6,1.48,-23.6,.77,2.745,pi,rough=.8);pic('mu1',2.6,1.48,-19.3,.77,2.745,pi,rough=.8);area((-21.4,2.4,1.9),6.5,.4,70,(1,.86,.66),(0,-.75,1))
    [ (tube([(x,y,z),(x+4,y+.6,z-1)],.008,CABLE,4,1)) for x,y,z in((-26,5,7),(-20,5.2,8))]
    wallZ(-2.8,2.75,0,1.0,-27.4,1,CWH) if 0 else None
    # steps going down to the street, in the west
    for i in range(7):bx(-28.0,-26.6+0,0,0,0,0,CAPS,0) if 0 else None
    bx(-27.6,-27.3,0,1.1,-2.8,2.75,CAPS,.02);[box(.05,1.0,.05,DKM,-26.9,.5,z,.004) for z in(-1.3,1.3)]
# ================================================================ moon, sky
area((0,15,2),58,24,620,(.45,.60,1),(0,-1,0),0)
area((0,16,1),58,24,7600,(.86,.94,1),(0,-1,0),1);area((-4,6,-17),60,14,3800,(1,.93,.84),(0,-.1,1),1);area((-16,17,-14),46,16,7500,(1,.93,.80),(.35,-.80,.70),1,.5)
OB=[(X0-1,DA+.34,-3.9,-2.76),(DB-.34,X1+1,-3.9,-2.76),(-29,29,2.68,14)]+[(x-.95,x+.95,z-.34,z+.34) for x,z in BN]+[(x-.2,x+.2,2.2,2.7) for x in(-23.2,-16.6,-10.6,-5.4,2.1,8.6,14.8)]+[(DA+.28,DA+.82,-2.76,-2.28),(12.3,13.0,-7.2,-6.4),(-3.1,-.5,1.5,2.7),(-25.4,-23.8,1.4,2.4),(3.0,4.2,-2.6,-2.1),(15.6,26.6,2.0,2.8)]+[(x-.42,x+.42,z-.42,z+.42) for x,z in((17.4,.55),(20.3,.45),(23.4,.55))]+[(15.85,16.15,-.6,-.3),(26.2,26.6,-.6,-.3)]
STAND=dict(rect=(-26.3,26.4,-7.0,2.6),obst=OB+[(-29,DA+.1,-8,-3.0),(DB-.1,29,-8,-3.0)],extra=[(DA+.5,-6.8),(DB-.5,-6.9),(9.7,-6.9),(9.7,-5),(DA+.5,-4.4),(DB-.5,-4.4)]);PROBE=(-2,1.9,-.6);BOUNDS=(-28.5,-4,-9.5,28.5,9,12.4)
VIEWS={'a':((-24.5,1.6,-.6),(-8,1.9,2)),'b':((-12,1.6,-1.6),(-7.4,2.8,8)),'c':((9.7,1.6,-6.6),(-8,-.6,-3.6)),'d':((13.6,1.6,-1.4),(22,1.7,4)),'e':((7.6,1.6,-2.4),(11,1.0,-8)),'f':((3,1.6,-1.8),(-8,1.6,1.8)),'g':((24,1.6,-1),(8,1.8,1)),'h':((-14,1.6,-1.8),(-24,2.2,5))}
