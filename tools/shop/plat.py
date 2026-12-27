# the platform of a small elevated city line (three looks). Same coordinates as the game: x along the line, z=0 the middle of the platform
from deco import *
K_={'pla':'stA','plu':'stU','ple':'stE','plk':'stK'}[SH];Z_=SH=='plk';A_,U_,E__=SH=='pla' or Z_,SH=='plu',SH=='ple';TERM=A_
if Z_:   # the airport: everything that is timber elsewhere is white and pale grey metal here
    _M=M
    def M(t,c=None,r=.5,*a,**k):return _M(t,c,r,*a,**k) if t!='hino' else _M('flat',[0xeef1f2,0xdde3e7,0xcfd7dc][(c>>8)%3],.32)
DX=[-12.6,-7.8,-3,3,7.8,12.6];CY=3.46;LCOL=0x0a86b4 if Z_ else 0x1a5fc0 if A_ else 0x1f6a44 if U_ else 0x9a7638
XT0=-27.0;XT1=18.6 if TERM else 27.0
LINE=M('flat',LCOL,.35);TRM=M('hino',0xa87a45,.42) if A_ else M('flat',0x1f4a36,.42) if U_ else BRA
FRM=ALU if A_ else M('flat',0x1f4a36,.4) if U_ else M('stel',0x6a5638,.35,.9)
STE=M('flat',0xe9e8e3,.42) if A_ else M('flat',0x24533c,.42) if U_ else M('flat',0x45443f,.38)
GB=M('stel',0xc6cacd,.32,.85) if not E__ else M('stel',0x55524d,.34,.88);PSB=M('flat',0xe6e8e9,.32) if not E__ else M('flat',0xaaa398,.32);PST=M('flat',0x24272b,.25)
CONC=M('conc',0xa9a59c,.85);CONL=M('conc',0xbcb8ae,.8);PAR=CONL if A_ else M('qtil',0x96584a,.8) if U_ else M('conc',0x77767a,.7)
TL=(1,.95,.87) if A_ else (1,1,1) if U_ else (1,.88,.72);LM=E_(0xfff2de if A_ else 0xffffff if U_ else 0xffe6c4,0,4.2)
def fl(x0,x1,z0,z1,y,m,s=1,sc=1):
    P=[(x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0)];t=TS[m['tex']]*sc;U=[(p[0]/t,p[2]/t) for p in P];quad(P if s>0 else P[::-1],m,U if s>0 else U[::-1])
SX0,SX1,SW=12.12,17.45,.76       # the hole of the stairs
FLR=M('vinl',0xc3c9cd,.2) if Z_ else M('vinl',0xc9c3b8,.38) if A_ else M('conc',0xb9b0a2,.62) if U_ else M('vinl',0xa39e95,.3)
# ================================================================ slab
with grp(0):
    for i in range(12):
        a=-18+i*3;b=a+3
        if b<=SX0:fl(a,b,-1.5,1.5,0,FLR,1,1.6)
    fl(12,SX0,-1.5,1.5,0,FLR,1,1.6)
    for s in(-1,1):fl(SX0,18,*( (SW,1.5) if s>0 else (-1.5,-SW)),0,FLR,1,1.6)
    fl(SX1,18,-SW,SW,0,FLR,1,1.6)
    JT=M('flat',0x6d6a63 if not E__ else 0x4a4844,.8)
    for i in range(1,60):
        x=-18+i*.6
        if SX0<x<SX1:[box(.004,.002,1.5-SW,JT,x,.0006,s*(1.5+SW)/2,0) for s in(-1,1)]
        else:box(.004,.002,3.0,JT,x,.0006,0,0)
    for z in(-.6,0,.6):box(SX0+18 if abs(z)<SW else 36,.002,.004,JT,(SX0-18)/2 if abs(z)<SW else 0,.0006,z,0)
    for s in(-1,1):
        bx(-18,18,-.10,.012,min(s*1.5,s*1.60),max(s*1.5,s*1.60),M('conc',0xd8d4ca,.6),.006);bx(-18,18,-1.12,-.10,min(s*1.42,s*1.52),max(s*1.42,s*1.52),CONC,0);[bx(-18+i*1.8-.06,-18+i*1.8+.06,-1.12,-.1,min(s*1.5,s*1.56),max(s*1.5,s*1.56),CONL,.004) for i in range(21)]
        for i in range(120):   # tactile line; a double pad in front of each door
            x=-17.85+i*.3;pic('tac_d',.297,.297,x,.0035,s*1.10,0,-pi/2,rough=.55)
        for d in DX:
            for j in range(4):
                if not(SX0-.2<d-.45+j*.3<SX1+.2):pic('tac_d',.297,.297,d-.45+j*.3,.0035,s*.80,0,-pi/2,rough=.55)
    for i in range(int((SX0-.2+17)/.3)):0
    for x in(-18,18):bx(x-.05,x+.05,-1.12,-.0,-1.5,1.5,CONC,0)
# ================================================================ platform screen doors: fixed parts (the leaves are live, between d±1.0)
def psd(s):
    z0=s*1.42
    with at(0,0,z0,0 if s<0 else pi):   # local +z faces the platform
        xs=[-17.6]
        for d in DX:xs+=[d-1.95,d+1.95]
        xs.append(17.6);xs=[x if s<0 else -x for x in xs] if 0 else xs
        for i in range(0,len(xs),2):
            a,b=xs[i],xs[i+1]
            if b-a<.05:continue
            c=(a+b)/2;w=b-a;box(w,.60,.05,PSB,c,.34,0,.004);box(w,.05,.06,LINE,c,.665,0,.002);box(w,.05,.085,PST,c,1.155,0,.012);box(w,.04,.07,GB,c,.02,0,.004)
            n=max(1,round(w/.95));[box(.045,1.15,.06,GB,a+j*w/n if 0<j<n else a+.022 if j==0 else b-.022,.575,0,.006) for j in range(n+1)]
            quad([(a,.69,0),(b,.69,0),(b,1.13,0),(a,1.13,0)],GLS);w>.9 and pic('lean',.30,0,a+w/n/2,.50,.0265)
        for i,d in enumerate(DX):
            for q in(-1,1):
                cx=d+q*1.475
                loft([(.95,.24,.045,0),(.95,.24,.045,.03)],PST,cx,0,0,4);loft([(.94,.25,.05,.03),(.94,.25,.05,1.16),(.94,.235,.05,1.24),(.90,.19,.05,1.275)],PSB,cx,0,0,4,cap=(0,1));loft([(.86,.15,.04,1.274),(.86,.15,.04,1.282)],PST,cx,0,0,4,cap=(0,1))
                box(.90,.06,.004,LINE,cx,.985,.1262,0);box(.90,.012,.004,WPL if not E__ else BRA,cx,.944,.1262,0);box(.86,.72,.003,M('flat',0xd9dcde if not E__ else 0x8f897f,.4),cx,.52,.1255,0);[cyl(.007,.007,.004,CH,cx+u*.40,v,.1275,8,0,r=(pi/2,0,0)) for u in(-1,1) for v in(.19,.85)]
                box(.02,1.12,.10,GB,cx-q*.482,.61,0,.004);box(.012,.90,.012,E_(0x9affc0,0,1.6),cx-q*.478,.66,.119,.002)
                pic('door%d'%((i if s<0 else 5-i)+1),.13,0,cx+q*.32,.78 if 0 else 1.09,.1268) if 0 else pic('door%d'%((i if s<0 else 5-i)+1),.15,0,cx-q*.30,.70,.1275)
                pic('rush' if q<0 else 'lean',.32,0,cx+q*.17,.76,.1275)
                cyl(.034,.034,.05,M('flat',0xd87818,.25),d+q*1.10,1.305,0,10,.008);box(.05,.03,.05,PST,d+q*1.24,1.295,.04,.006)   # lamp, sensor
            box(2.0,.012,.10,SS,d,.006,0,.003);[box(.008,.014,.09,DG,d-.95+j*.05,.007,0,0) for j in range(0,39,3)]
with grp(0):psd(-1);psd(1)
# ================================================================ canopy
CX=[-12,-6,0,6,12]
with grp(0):
    RF=CY
    if Z_:   # a white vault of ribs, open to the sky along its crown
        vy=lambda z:RF+.02+1.05*max(0,1-(z/3.72)**2)
        for s in(-1,1):
            surf(lambda u,v:(-16+32*u,vy(s*(.62+3.10*v)),s*(.62+3.10*v)),32,12,M('flat',0xf1f3f4,.5),(32,3.4),two=1)
            for k in(1.55,2.75):bx(-15.9,15.9,vy(k)-.045,vy(k)-.012,s*k-.05,s*k+.05,LM,.003);area((0,vy(k)-.06,s*k),31.5,.09,150 if k<2 else 110,TL)
            box(32,.10,.07,STE,0,vy(.62)-.02,s*.62,.006)
        for i in range(33):x=-16+i;tube([(x,vy(z)-.035,z) for z in np.linspace(-3.70,3.70,19)],.028 if i%3 else .055,STE,6,1)
        quad([(-16,vy(0),.62),(16,vy(0),.62),(16,vy(0),-.62),(-16,vy(0),-.62)][::-1],E_(0xdcebf6,1,.8));[box(.03,.05,1.2,ALU,-15.5+i,vy(0)-.03,0,0) for i in range(32)];area((0,vy(0)-.05,0),31,1.1,420,(1,1,1),(0,-1,0),1)
        CY_=0
    elif A_:   # white steel ribs, pine louvres across, line lights between them
        flat(-16,16,-3.72,3.72,RF+.02,-1,M('hino',0xa87c48,.6));[box(.05,.13,7.36,[M('hino',0xc79a62,.45),M('hino',0xb98a50,.45),M('hino',0xd2a872,.45)][(i*7)%3],-15.9+i*.30,RF-.06,0,.003,'z') for i in range(107)]
        for z in(-2.75,-.95,.95,2.75):bx(-15.9,15.9,RF-.165,RF-.125,z-.035,z+.035,LM,.003);bx(-15.9,15.9,RF-.125,RF-.10,z-.05,z+.05,STE,0);area((0,RF-.18,z),31.5,.07,150 if abs(z)<1 else 110,TL)
    elif U_:   # corrugated white roof on green riveted steel, old-school tubes in enamel trays
        def cor(u,v):
            x=-16+32*u;z=-3.74+7.48*v;return(x,RF+.06+abs(z)*.075+.018*math.sin(x*2*pi/.16),z)
        surf(lambda u,v:cor(u,v),800,2,M('flat',0xe6e4dc,.6),(32,7.5),ang=60)
        for z in(-3.3,-2.2,-1.1,1.1,2.2,3.3):bx(-16,16,RF-.02+abs(z)*.075,RF+.045+abs(z)*.075,z-.03,z+.03,STE,.004)
        for x in np.arange(-14.6,15,2.9):
            for z in(-1.0,1.0):
                bx(x-.64,x+.64,RF-.24,RF-.20,z-.10,z+.10,WPL,.008);bx(x-.60,x+.60,RF-.262,RF-.24,z-.05,z-.02,LM,.004);bx(x-.60,x+.60,RF-.262,RF-.24,z+.02,z+.05,LM,.004);[cyl(.007,.007,.25,STE,x+q*.45,RF-.08,z,6,0) for q in(-1,1)];area((x,RF-.28,z),1.2,.12,36,TL)
    else:   # charcoal slats, warm lines, brass
        flat(-16,16,-3.72,3.72,RF+.02,-1,M('flat',0x141416,.6));[box(31.9,.10,.035,M('wood',0x7a5638,.5),0,RF-.05,-3.6+i*.15,.003,'x') for i in range(49)]
        for z in(-2.62,-.97,.97,2.62):bx(-15.9,15.9,RF-.125,RF-.10,z-.03,z+.03,LM,.003);area((0,RF-.14,z),31.5,.06,300 if abs(z)<1 else 190,TL)
    for s in(-1,1):   # fascia and gutter
        zz=s*3.76;bx(-16.05,16.05,RF-.14,RF+.36,zz-.02,zz+.02,STE,.004);bx(-16.05,16.05,RF-.16,RF-.13,zz-.05,zz+.03,FRM,.004);tube([(-15.9,RF+.30,zz+s*.09),(15.9,RF+.30,zz+s*.09)],.055,GB,8,1)
    for x in(-16.05,16.05):bx(x-.02,x+.02,RF-.14,RF+.36,-3.76,3.76,STE,.004)
    flat(-16,16,-3.74,3.74,RF+.34,1,CONC);flat(-16,16,-3.74,3.74,RF+.335,-1,STE)
    for x in CX:
        lathe([(.19,0),(.19,.02),(.16,.03),(.0,.03)],GB,x,0,0,20);[cyl(.014,.014,.03,CH,x+.165*math.cos(a),.03,.165*math.sin(a),6,.004) for a in np.arange(4)*pi/2+.78]
        if A_:
            cyl(.095,.095,2.35,STE,x,1.19,0,20,0);[tube([(x,2.25,0),(x,2.60,s*.30),(x,3.05,s*1.35),(x,3.28,s*3.1)],[.092,.085,.07,.045],STE,12,6) for s in(-1,1)];box(.10,.16,7.4,STE,x,RF-.21,0,.008,'z');lathe([(.098,0),(.104,.01),(.104,1.05),(.098,1.06)],M('hino',0xbd9058,.4),x,.03,0,20)
        elif U_:
            for q in(-1,1):box(.18,3.3,.014,STE,x,1.65,q*.09,.003);[lathe([(.012,0),(.010,.006),(0,.008)],STE,x+u*.06,v,q*.097,6,r=(q*pi/2,0,0)) for u in(-1,1) for v in np.arange(.3,3.2,.29)]
            box(.014,3.3,.17,STE,x,1.65,0,.002);box(.13,.20,7.4,STE,x,RF-.13,0,.004,'z')
            for q in(-1,1):   # curved knee brackets with a ring
                tube([(x,2.35,q*.10),(x,2.72,q*.30),(x,3.02,q*.72),(x,3.22,q*1.45)],.030,STE,8,6);tube([(x,3.0+.10*math.cos(a),q*.28+.10*math.sin(a)) for a in np.linspace(0,2*pi,13)],.012,STE,6,1,False)
            box(.21,.9,.21,M('flat',0xe8c020,.5),x,.0,0,0) if 0 else None
        else:
            loft([(.20,.20,.03,.03),(.20,.20,.03,3.40)],STE,x,0,0,4,cap=(0,0));[box(.012,3.3,.03,BRA,x+u*.101,1.7,0,.002) for u in(-1,1)];[box(.03,3.3,.012,BRA,x,1.7,u*.101,.002) for u in(-1,1)];box(.14,.20,7.4,STE,x,RF-.19,0,.006,'z');lathe([(.0,0),(.17,0),(.19,.02),(.19,.05),(.0,.05)],E_(0xffe0b0,0,2.6),x,3.17,0,20) if 0 else None
    # cable duct along the middle with everything that hangs from it
    bx(-15.6,15.6,3.10,3.19,-.13,.13,GB if not U_ else STE,.006);[cyl(.010,.010,.30,FRM,x,3.30,q*.09,6,0) for x in np.arange(-15,15.1,2.5) for q in(-1,1)]
    def hang(n,w,x,y,z,ry,t=.07,back=None,e=.95):
        h=w/PR[n][4]
        with at(x,y,z,ry):
            box(w+.04,h+.04,t,PST,0,0,0,.006);pic(n,w,h,0,0,t/2+.0015,rough=.25,e=(0,e));back and pic(back,w,h,0,0,-t/2-.0015,pi,rough=.25,e=(0,e));[cyl(.010,.010,3.12-y-h/2,FRM,q*w*.36,(3.12-y+h/2)/2,0,8,0) for q in(-1,1)]
    TO={'stA':('stE','stE'),'stU':('stE','stA'),'stE':('stE','stA'),'stK':('stA','stA')}[K_]   # the board called stE reads 空港, where the line ends
    for x in(-13.4,-4.0 if 0 else 1.9,8.2):
        for tr,s in((0,-1),(1,1)):hang(f'ban{tr+1}_{TO[tr]}',1.75,x,2.76,s*.62,pi if s>0 else 0) if 0 else hang(f'ban{tr+1}_{TO[tr]}',1.75,x,2.76,s*.17 if 0 else s*.075,0 if s>0 else pi,.05)
    hang('deguchi',1.9,11.2,2.55,0,-pi/2,.08,'deguchi') if 0 else hang('deguchi',1.5,10.9,2.72,0,-pi/2,.08,'deguchi')
    with at(-1.5,2.85,0):box(2.92,.82,.13,BLK,0,0,0,.01);[box(2.98,.03,.17,FRM,0,q*.425,0,.004) for q in(-1,1)]     # its picture is live
    pic('exit',.62,0,12.05,2.62,0,-pi/2,e=(0,1.0)) if 0 else None
    for x in(-14.8,-9,-2.9 if 0 else 4.4,13.4):   # cameras and speakers
        for q in(-1,1):
            with at(x,3.02,q*.07,0 if q>0 else pi):box(.07,.07,.20,WPL,0,0,.14,.016,r=(.32,0,0));cyl(.026,.026,.01,BLKg,0,-.033,.236,12,0,r=(pi/2+.32,0,0));cyl(.012,.012,.10,WPL,0,.05,.09,8,0)
            with at(x+.7,2.98,q*.09,0 if q>0 else pi):loft([(.10,.07,.02,0),(.20,.12,.03,.14)],WPL,0,0,.10,3,rx=pi/2+.35);box(.05,.10,.04,WPL,0,.07,.05,.006)
# ================================================================ name boards on legs, line map with posters behind
with grp(0):
    for x in(-9,3):
        w=1.95;h=w/PR['nb_'+K_][4]
        with at(x,1.62,0):
            box(w+.10,h+.10,.12,GB if not U_ else STE,0,0,0,.012);[pic('nb_'+K_,w,h,0,0,.0615 if r==0 else -.0615,r,rough=.2,e=(0,.95)) for r in(0,pi)];[loft([(.07,.05,.012,0),(.07,.05,.012,1.0)],GB if not U_ else STE,q*(w/2-.12),-1.62,0,3) for q in(-1,1)];[lathe([(.09,0),(.09,.012),(0,.014)],GB,q*(w/2-.12),-1.62,0,16) for q in(-1,1)]
    with at(-6.75 if 0 else -4.35,0,0) if 0 else at(-7.35,0,0):
        pass
    with at(4.72 if 0 else 0,0,0):pass
    with at(-13.2,0,0):   # map stand
        w=1.75;h=w/PR['rosen'][4];box(w+.12,1.30,.09,GB if not U_ else STE,0,1.42,0,.010);pic('rosen',w,h,0,1.65,.0465,rough=.2,e=(0,.8));pic('nt0',.32,0,-.62,1.05,.0465);pic('nt1',.32,0,-.24,1.05,.0465);pic('nt0',.32,0,.14,1.05,.0465)
        [pic(n,.53,.53/PR[n][4],-.60+i*.60,1.42,-.0465,pi,rough=.2,e=(0,.7)) for i,n in enumerate(('po1','po5','po7'))];[loft([(.07,.05,.012,0),(.07,.05,.012,.80)],GB if not U_ else STE,q*(w/2-.1),0,0,3) for q in(-1,1)]
# ================================================================ benches (seat height .45, facing +z)
def bench(x):
    with at(x,0,0):
        box(2.12,.045,.06,PST,0,.37,.02,.006);[loft([(.06,.42,.012,0),(.06,.42,.012,.02),(.05,.07,.012,.05),(.05,.07,.012,.37)],GB,q*.72,0,0,3) for q in(-1,1)]
        for i in range(4):
            c=-.75+i*.5
            if A_ or E__:
                w=M('leat',0x1f4560,.45) if Z_ else M('hino',0xbd9058,.42) if A_ else M('leat',0x2c2927,.45);box(.46,.035 if A_ else .06,.42,w,c,.435 if A_ else .425,.04,.012,'x',r=(-.05,0,0));box(.46,.36,.028 if A_ else .05,w,c,.72,-.205,.012,'x',r=(-.20,0,0));box(.04,.30,.03,PST,c,.55,-.20,.004,r=(-.2,0,0))
            else:
                m=M('flat',[0x2f7a52,0x2f7a52,0x2f7a52,0xd8702a][i],.35);loft([(.44,.42,.08,.40),(.46,.44,.09,.425),(.44,.42,.08,.44),(.34,.32,.06,.425)],m,c,0,.04,5)
                surf(lambda u,v:(c+(u-.5)*.44*(1-.25*v**3),.44+v*.40,-.165-v*.07-.05*(1-(2*u-1)**2)),6,6,m,two=1)
        for i in range(5):
            c=-1.0+i*.5;box(.035,.03,.34,GB if not E__ else BRA,c,.66,-.02,.008);box(.03,.24,.03,GB,c,.53,.12,.006)
with grp(0):bench(-11);bench(6)
# ================================================================ vending machines
def vend(x,k):
    c=[0xeceeef,0xc0281c][k];b=M('flat',c,.28)
    with at(x,0,.30):
        W,Hh,Dp=.76,1.83,.66;box(W,Hh-.06,Dp-.06,b,0,Hh/2+.03,-.03,.012);box(W-.06,.06,Dp-.1,PST,0,.03,-.03,0);f=Dp/2
        bx(-W/2,W/2,1.66,Hh,f-.06,f,b,.01);bx(-W/2,-W/2+.03,.78,1.66,f-.06,f,b,.004);bx(W/2-.03,W/2,.78,1.66,f-.06,f,b,.004);bx(-W/2,W/2,.06,.78,f-.06,f,b,.01);pic(f'vh{k}',.66,.66/PR[f'vh{k}'][4]*.9,0,1.745,f+.0015,e=(0,1.1))
        bx(-W/2+.03,W/2-.03,.78,1.66,f-.20,f-.18,E_(0xffffff,0,1.5),0);area((0,1.63,f-.08),.64,.05,5,(1,1,1))
        for r in range(3):
            y=.83+r*.275;bx(-W/2+.03,W/2-.03,y-.018,y,f-.18,f-.045,WPL,0)
            for i in range(9):
                X=-.312+i*.078
                if (r+k)%3==2 or r==0:can((i*2+r*3+k*5)%16,X,y,f-.105,0,10)
                else:pet((i+r*4+k*3)%14,X,y,f-.105,0,.98,10)
                box(.050,.018,.006,LG,X,y-.032 if r else y-.030,f-.044,.001);box(.026,.010,.004,E_(0x40a0ff if i%4 else 0xff5a40,0,1.2),X,y-.032 if r else y-.030,f-.040,0)
            pic('rail',.68,.022,0,y-.010,f-.0435,0,0)
        quad([(-W/2+.03,.78,f-.01),(W/2-.03,.78,f-.01),(W/2-.03,1.66,f-.01),(-W/2+.03,1.66,f-.01)],GLS)
        pic('vpay',.30,0,.17,.655,f+.0015,rough=.3,e=(0,.5));bx(-.30,.12 if 0 else .30,.20,.42,f-.012,f+.004,PST,.012);bx(-.27,.27,.22,.40,f+.002,f+.010,M('flat',0x15171a,.15),.01);bx(-.30,-.06,.60,.72,f,f+.004,WPL,.004);pic('ic',.09,.09,-.24,.66,f+.0055)
with grp(0):vend(-15.5,0);vend(-14.7,1)
with grp(0):   # recycling bins, in one stainless housing
    for i in range(3):
        with at(-3+i*.46,0,.62):
            c=[BLU if 0 else M('flat',0x1a5fc0,.4),M('flat',0xe07a10,.4),M('flat',0x0b8a4a,.4)][i];loft([(.44,.40,.03,.03),(.44,.40,.03,.86),(.44,.30,.03,.98),(.42,.28,.03,.995)],GB,0,0,0,4);box(.40,.03,.36,PST,0,.015,0,0);box(.36,.42,.004,c,0,.37,.2015,0);pic(f'bin{i}',.30,0,0,.72,.202);box(.10,.012,.02,CH,0,.55,.207,.004)
            with at(0,.922,.176,0,1,-.68):lathe([(.085,0),(.085,.006),(.066,.008),(.066,-.01)],CH,0,0,0,22,r=(pi/2,0,0));cyl(.066,.066,.002,BLK,0,0,.001,20,0,r=(pi/2,0,0))
    # on the columns: emergency button, extinguisher box
    for x,s in((6,1),(-6,-1)):
        with at(x,0,0,0 if s>0 else pi):box(.17,.25,.09,YEL,0,1.32,.155,.012);pic('emg',.145,.203,0,1.32,.2015);cyl(.030,.034,.03,RED,0,1.316,.212,18,.006,r=(pi/2,0,0));box(.06,.5,.06,GB,0,1.62,.13,.004);lathe([(.035,0),(.045,.02),(.045,.07),(.03,.10),(0,.105)],E_(0xff4030,0,1.2),0,1.88,.13,16)
    with at(-12,0,0,0):box(.28,.60,.17,RED,0,.55,.185,.012);box(.18,.34,.006,BLKg,0,.55,.272,.002)
    for x in(0,12):pic('po%d'%(3 if x else 6),.42,0,x,1.55,.115 if not E__ else .112,0,rough=.3) if 0 else None
# ================================================================ stairs down
STP=M('conc',0xc4bfb4,.5) if A_ else M('conc',0xb0a698,.6) if U_ else M('conc',0x8f8a82,.4);NOS=M('flat',0xe0a81a,.5);WD=M('flat',0xe6e3da,.5) if A_ else M('wtil',0x2f6a4c,.16) if U_ else M('flat',0x2a2a2d,.35)
with grp(0):
    n=16;run=(SX1+2.2-SX0)/n;ri=.17
    for i in range(n):x=SX0+.02+i*run;bx(x,x+run+.02,-(i+1)*ri-.05,-(i+1)*ri,-SW,SW,STP,.002);bx(x-.012,x,-(i+1)*ri,-i*ri,-SW,SW,STP,0);bx(x+.004,x+.05,-(i+1)*ri-.002,-(i+1)*ri+.004,-SW+.04,SW-.04,NOS,.001)
    for s in(-1,1):quad([(SX0,-3.2,s*SW),(SX1+2.4,-3.2,s*SW),(SX1+2.4,0,s*SW),(SX0,0,s*SW)][::-s if 0 else (1 if s<0 else -1)],WD)
    quad([(SX1,-1.0,-SW),(SX1,-1.0,SW),(SX1+2.4,-1.45,SW),(SX1+2.4,-1.45,-SW)],WPL);quad([(SX1,0,SW),(SX1,0,-SW),(SX1,-1.0,-SW),(SX1,-1.0,SW)],WD);quad([(SX1+2.4,-3.2,SW),(SX1+2.4,-3.2,-SW),(SX1+2.4,-1.4,-SW),(SX1+2.4,-1.4,SW)],E_(0xfff0dc,0,.8));area((SX1+2.2,-1.9,0),1.2,.8,14,TL,(-1,-.2,0));area((15.5,.02+3.0,0),4,.3,1,TL)
    for s in(-1,1):   # enclosure: solid foot, glass, rail; posters on the platform side
        z=s*(SW+.05);bx(SX0,17.6,0,1.02,z-.035,z+.035,PSB,.006);bx(SX0,17.6,1.02,1.06,z-.045,z+.045,FRM,.006);quad([(SX0,1.06,z),(17.6,1.06,z),(17.6,1.42,z),(SX0,1.42,z)],GLS);tube([(SX0,1.44,z),(17.6,1.44,z)],.024,GB,10,1);[cyl(.014,.014,.40,GB,x,1.24,z,8,0) for x in np.linspace(SX0+.03,17.57,6)];tube([(SX0-.02,.82,z-s*.10),(SX0+.25,.80,z-s*.10),(SX1+2,-2.2,z-s*.10)],.02,GB,10,1);loft([(.07,.09,.02,0),(.07,.09,.02,1.44),(.05,.07,.02,1.47)],GB,SX0-.01,0,z,4)
        [frame(k,.56,x,.52,z+s*.036,0 if s>0 else pi,FRM,.016,0) if 0 else None for k,x in()]
        for i,(k,x) in enumerate((('po0',13.0),('po2',13.75),('po4',14.5),('po6',15.9),('po1',16.65))):
            u=PR[k];w=.60
            with at(x,.53,z+s*.036,0 if s>0 else pi):box(w+.04,.90,.012,FRM,0,0,.004,.002);pic(k,w,w/u[4],0,0,.0115,rough=.25)
    bx(17.55,17.62,0,1.42,-SW-.08,SW+.08,PSB,.004);pic('noexit',.9,0,17.545,1.25,0,-pi/2)
# ================================================================ platform ends
with grp(0):
    for x,s in((-17.95,1),(17.95,-1)):
        for z in np.linspace(-1.42,1.42,14):cyl(.012,.012,1.10,GB,x,.58,z,8,0)
        for y in(.06,1.14):box(.04,.04,2.96,GB if y<1 else YEL,x,y,0,.01)
        box(.012,.30,1.35,WPL,x+s*.022,.80,0,.003);pic('noexit',1.26,0,x+s*.030,.80,0,pi/2 if s>0 else -pi/2)
# ================================================================ track bed
BAL=M('ston',0x77716a,.95);RUS=M('stel',0x5e4436,.7,.5);RTP=M('stel',0xc4c8cc,.18,.95);SLP=M('conc',0xa39d92,.85)
with grp(0):
    rb=random.Random(4)
    for tr in(-3.6,3.6):
        a,b=(tr-1.95,tr+1.75) if tr<0 else (tr-1.75,tr+1.95)
        def bed(u,v,a=a,b=b):x=XT0+(XT1-XT0)*u;return(x,-1.135+.03*math.sin(x*9+v*20)*math.sin(x*4.3+v*31)-.05*abs(2*v-1)**4,b+(a-b)*v)
        surf(bed,90,9,BAL,(XT1-XT0,b-a),ang=80)
        for i in range(int((XT1-XT0)/.62)):
            x=XT0+.3+i*.62;loft([(.22,2.05,.02,-1.16),(.20,2.03,.02,-1.055)],SLP,x,0,tr,1,cap=(0,1))
            for o in(-.53,.53):box(.15,.03,.24,RUS,x,-1.045,tr+o,0);box(.05,.03,.20,PST,x,-1.02,tr+o,0)
        for o in(-.53,.53):
            L=XT1-XT0;c=(XT0+XT1)/2;box(L,.018,.13,RUS,c,-1.022,tr+o,.003);box(L,.10,.02,RUS,c,-.97,tr+o,.002);box(L,.035,.065,RUS,c,-.918,tr+o,.008);box(L,.004,.05,RTP,c,-.8995,tr+o,.001)
        if TERM:   # buffer stop
            x=XT1-.7;[(box(1.5,.09,.09,YEL,x-.5,-.62,tr+o,.008,r=(0,0,.55)),box(.11,1.0,.11,YEL,x+.1,-.55,tr+o,.008)) for o in(-.53,.53)];box(.16,.36,2.3,RED,x-.02,-.10,tr,.012);pic('tora',2.2,.32,x-.105,-.10,tr,-pi/2);bx(XT1-4.2,XT1-.2,-1.12,-.98,tr-.95,tr+.95,M('ston',0xc8b68c,.95),.02);box(.05,.16,.16,PST,x-.05,.18,tr,.01);cyl(.055,.055,.03,E_(0xff2a1a,0,5),x-.085,.18,tr,16,.004,r=(0,0,pi/2))
    # parapets with coping, conduits, the wall at the end
    for s in(-1,1):
        z=s*5.45;bx(XT0,XT1,-1.3,-.05,z-.12,z+.12,PAR,0);bx(XT0,XT1,-.05,.05,z-.17,z+.17,CONL,.01);[tube([(XT0,-.42+i*.07,z-s*.15),(XT1,-.42+i*.07,z-s*.15)],.022,[MG,PST,MG][i],6,1) for i in range(3)];[box(.05,.26,.05,GB,x,-.35,z-s*.14,.004) for x in np.arange(XT0+1,XT1,2.4)]
        for x in np.arange(XT0+3,XT1,3):box(.012,1.2,.01,PST,x,-.66,z-s*.121,0)
        [cyl(.02,.02,.95,GB,x,.50,z,8,0) for x in np.arange(XT0+.5,XT1,1.8)];[tube([(XT0,y,z),(XT1,y,z)],.018,GB,8,1) for y in(.5,.95)]
    if TERM:
        X=XT1;wallZ(-5.7,5.7,-1.3,3.0,X,-1,PAR if not U_ else CONL);bx(X+.012,X+.4,-1.3,3.0,-5.72,5.72,CONC,0);bx(X-.06,X+.46,3.0,3.10,-5.78,5.78,CONL,.01);w=4.6
        with at(X-.03,2.05,0,-pi/2):box(w+.1,w/PR['owari'][4]+.1,.06,PST,0,0,0,.008);pic('owari',w,0,0,0,.0315,rough=.3,e=(0,.8))
        for z in(-3.6,3.6):box(.05,.7,.55,WPL,X-.03,1.55 if 0 else .75,z,.004);pic('dig0',.50,.62,X-.058,.75,z,-pi/2) if 0 else None
    # masts, wires, signals
    for x in((-2,) if TERM else (-2,24)):
        for s in(-1,1):
            loft([(.30,.30,.05,-1.3),(.24,.24,.05,5.6),(.0,.0,.0,5.62)],CONC if not E__ else PST,x,0,s*5.85,3);tube([(x,5.05,s*5.8),(x,5.05,s*3.0)],.030,GB,8,1);tube([(x,4.35,s*5.8),(x,5.0,s*3.9)],.020,GB,8,1);[lathe([(.02,0),(.05,.01),(.02,.03),(.05,.04),(.02,.06),(.05,.07),(.02,.09)],M('flat',0xe8e4dc,.2),x,4.86,s*z,10) for z in(3.6,4.3)]
    for s in(-1,1):tube([(XT0,4.85,s*3.6),(XT1-.3,4.85,s*3.6)],.010,PST,5,1);tube([(XT0,5.10,s*3.6)]+[(x,5.10-.10*math.sin((x+2)%4*pi/4) if 0 else 5.10,s*3.6) for x in(0,)]+[(XT1-.3,5.10,s*3.6)],.010,PST,5,1);[tube([(x,4.85,s*3.6),(x,5.10,s*3.6)],.004,PST,4,1) for x in np.arange(XT0+2,XT1,4)]
    for x,s in(((-20.6,1),) if TERM else ((-20.6,1),(20.6,-1))):
        for z in(-5.0,5.0):
            cyl(.05,.06,3.3,GB,x,.55,z,12,0);loft([(.30,.16,.10,0),(.30,.16,.10,.92)],BLK,x,1.75,z,5,ry=pi/2)
            for y,c,e in((2.44,0x2aff7a,5),(2.18,0x3a2a08,0),(1.94,0x380c0c,0)):
                m=E_(c,0,e) if e else M('flat',c,.2);cyl(.075,.075,.02,m,x+s*.082,y,z,18,.003,r=(0,0,pi/2));lathe([(.09,0),(.095,.13)],BLK,x+s*.085,y,z,14,r=(0,0,-s*pi/2),a0=0,a1=2*pi) if 0 else None;box(.14,.012,.19,BLK,x+s*.15,y+.10,z,.004)
# ================================================================ daylight from both open sides and between canopy and parapet
for s in(-1,1):area((-4 if TERM else 0,1.9,s*6.4),50,4.4,2000,(1,1,1),(0,-.12,-s),1);area((-4 if TERM else 0,5.6,s*4.85),50,1.9,1300,(1,1,1),(0,-1,0),1)
area((-22,5.6,0),10,8,1100,(1,1,1),(0,-1,0),1)
if not TERM:area((22,5.6,0),10,8,1100,(1,1,1),(0,-1,0),1)
STAND=dict(rect=(-17.2,17.2,-1.15,1.15),obst=[(12.0,17.6,-.82,.82)],extra=[(x,z) for x in(-14.5,-9.5,-4.5,.5,5.5,10.5,14.5) for z in(-3.6,3.6,-3,3)]+[(-26,-3.6),(-26,3.6)]+([] if TERM else [(26,-3.6),(26,3.6)]))
PROBE=(-1.6 if 0 else 1.0,1.7,.75);BOUNDS=(-18,-1.1,-5.4,18.6,CY,5.4);OUT_=None
VIEWS={'a':((-17.0,1.6,.2),(0,1.4,0)),'b':((9.5,1.6,-.6),(-6,1.4,.4)),'c':((-9,1.6,.9),(-15.2,1.2,.2)),'d':((9.0,1.6,.7),(16,.6,0)),'e':((-3.5,1.6,3.6),(1.5,1.0,-1.0)),'f':((8.6,1.6,1.1),(4.5,1.1,-.2))}
