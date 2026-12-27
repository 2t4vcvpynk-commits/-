# the ticket hall of a small city station (three looks); z=0 is the middle of the hall, the street at +6, the stairs at -6
from deco import *
S_=SH;K_={'sta':'stA','stu':'stU','ste':'stE','stk':'stK'}[S_];Z_=S_=='stk';A_,U_,E__=S_=='sta' or Z_,S_=='stu',S_=='ste'
if Z_:   # the airport: everything that is timber elsewhere is white and pale grey metal here
    _M=M
    def M(t,c=None,r=.5,*a,**k):return _M(t,c,r,*a,**k) if t!='hino' else _M('flat',[0xeef1f2,0xdde3e7,0xcfd7dc][(c>>8)%3],.32)
H={'stk':4.4,'sta':4.4,'stu':3.4,'ste':3.9}[S_];X0,X1,Z0,Z1=-6,6,-6,6;XL=-5.2;XR=5.1
def fl(x0,x1,z0,z1,y,m,sc,s=1):
    P=[(x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0)];t=TS[m['tex']]*sc;U=[(p[0]/t,p[2]/t) for p in P];quad(P if s>0 else P[::-1],m,U if s>0 else U[::-1])
FLR=M('vinl',0xc6ccd0,.16) if Z_ else M('vinl',0xcfc8bb,.26) if A_ else M('qtil',0xa06a50,.42) if U_ else M('vinl',0x9a958c,.2);FS=2 if not U_ else 1
WAL=M('flat',0xf1f3f4,.4) if Z_ else M('flat',0xf0ede6,.5) if A_ else M('plas',0xe9dfca,.95) if U_ else M('conc',0x9b958b,.5)
WLO=M('hino',0xbd9058,.4) if A_ else M('wtil',0x2f6a4c,.14) if U_ else M('flat',0x232327,.3);DH=1.12 if A_ else 1.3 if U_ else .22
TRM=M('hino',0xa87a45,.42) if A_ else M('flat',0x1f4a36,.4) if U_ else BRA
FRM=ALU if A_ else M('flat',0x1f4a36,.4) if U_ else M('stel',0x6a5638,.35,.9)
GB=SS if A_ else M('stel',0xd2d6d4,.3,.9) if U_ else M('stel',0x4c4944,.32,.9);GT=M('flat',0x17191c,.12) if not U_ else M('flat',0x18382a,.15);GL=E_({'stk':0x58e0ff,'sta':0x58c8ff,'stu':0x7dffb0,'ste':0xffc878}[S_],0,2.2)
TL=TL2=(1,1,1) if U_ else (1,.93,.82) if A_ else (1,.88,.72);LM=E_(0xffffff if U_ else 0xfff0d8 if A_ else 0xffe6c4,0,4.2)
def wall(ax,c,a,b,s,y0=0,y1=None,lo=1):
    y1=y1 or H;f=wallX if ax=='x' else wallZ
    if lo and y0<DH:
        f(a,b,DH,y1,c,s,WAL);d=.02
        if A_:   # upright timber slats on a dark backing
            f(a,b,y0,DH,c,s,M('flat',0x2a2320 if not Z_ else 0x3c5a6c,.7));n=int((b-a)/.09)
            for i in range(n):
                q=a+(i+.5)*(b-a)/n;w=[WLO,M('hino',0xb18449,.42),M('hino',0xc79c66,.4)][(i*5)%3]
                box(*((.066,DH-.10,.03) if ax=='x' else (.03,DH-.10,.066)),w,*((q,DH/2+.05,c+s*.015) if ax=='x' else (c+s*.015,DH/2+.05,q)),.003,'y')
        else:f(a,b,y0,DH,c+s*.004,s,WLO)
        for y,h,t,m in((DH,.05,.045,TRM),(.05,.10,.035,DG if not E__ else BKM)):box(*((b-a,h,t) if ax=='x' else (t,h,b-a)),m,*(((a+b)/2,y,c+s*t/2) if ax=='x' else (c+s*t/2,y,(a+b)/2)),.003)
        if E__:
            for i in range(1,int((b-a)/1.2)+1):
                q=a+i*(b-a)/(int((b-a)/1.2)+1);box(*((.012,y1-DH,.008) if ax=='x' else (.008,y1-DH,.012)),BRA,*((q,(y1+DH)/2,c+s*.004) if ax=='x' else (c+s*.004,(y1+DH)/2,q)),0)
    else:f(a,b,y0,y1,c,s,WAL)
    if A_:
        k=max(1,round((b-a)/1.2));y=max(y0,DH if lo else y0)
        for i in range(1,k):q=a+i*(b-a)/k;box(*((.007,y1-y,.003) if ax=='x' else (.003,y1-y,.007)),M('flat',0xa8a49a,.7),*((q,(y+y1)/2,c+s*.0008) if ax=='x' else (c+s*.0008,(y+y1)/2,q)),0)
        for v in(2.32,3.38):v<y1 and box(*((b-a,.007,.003) if ax=='x' else (.003,.007,b-a)),M('flat',0xa8a49a,.7),*(((a+b)/2,v,c+s*.0008) if ax=='x' else (c+s*.0008,v,(a+b)/2)),0)
def sign(n,w,x,y,z,ry=0,t=.09,both=None,rods=1,e=.85,top=None,fr=None):
    """a hanging light box, printed on one or both faces"""
    h=w/PR[n][4]
    with at(x,y,z,ry):
        box(w+.05,h+.05,t,fr or DG,0,0,0,.006);pic(n,w,h,0,0,t/2+.0015,rough=.25,e=(0,e));both and pic(both,w,w/PR[both][4],0,0,-t/2-.0015,pi,rough=.25,e=(0,e))
        if rods:[cyl(.011,.011,(top or H)-y-h/2,FRM,q*w*.36,((top or H)-y+h/2)/2,0,8,0) for q in(-1,1)];[cyl(.035,.035,.012,FRM,q*w*.36,(top or H)-y-.006,0,12,0) for q in(-1,1)]
# ================================================================ shell
with grp(0):
    fl(XL,XR,Z0,Z1,0,FLR,FS);fl(X0,XL,Z0,-.9,0,FLR,FS);fl(XR,X1,Z0,-4.6,0,FLR,FS)
    wall('x',Z0,X0,-2.6,1);wall('x',Z0,2.6,X1,1);wall('z',X0,Z0,-1,1);wall('z',X1,Z0,-4.6,-1);wall('z',XL,-1,Z1,1)
    wall('z',XR,.6,2.0,-1);wall('z',XR,5.4,Z1,-1);wallZ(2.0,5.4,2.75,H,XR,-1,WAL);wallX(X0,XL,0,H,-1,-1,WAL)
    bx(-2.6,2.6,H-.02,H+.3,Z0-.15,Z0+.02,TRM,.004);[bx(x-.05,x+.05,0,H-.02,Z0-.12,Z0+.03,TRM,.004) for x in(-2.595,2.595)]
    CE=M('flat',0xaebcc4,.7) if Z_ else M('conc',0xc9c6bf,.7) if A_ else M('flat',0x141416,.6);
    if U_:
        ceilgrid(X0,X1,Z0,Z1,H)
        for x in(-4.2,-1.8,.6,3.0):
            for z in(-4.8,-2.4,0,2.4,4.8):led(x,x+.6,z-.3,z+.3,H,24)
    else:flat(X0,X1,Z0,Z1,H,-1,CE)
    if A_:
        for i in range(30):x=-5.84+i*.405;box(.06,.22,Z1-Z0,[M('hino',0xc79a62,.42),M('hino',0xb98a50,.42),M('hino',0xd2a872,.42)][(i*7)%3],x,H-.17,0,.004,'z')
        for x in(-4.42,-1.99,.44,2.87,5.3):bx(x-.045,x+.045,H-.26,H-.22,Z0+.2,Z1-.2,LM,.004);bx(x-.06,x+.06,H-.22,H-.06,Z0+.2,Z1-.2,BKM,0);area((x,H-.28,0),.09,11.4,92,TL)
    if E__:
        for i in range(8):z=-5.2+i*1.5;bx(X0+.2,X1-.2,H-.02,H-.004,z-.03,z+.03,LM,0);area((0,H-.03,z),11.4,.06,64,TL)
        for i in range(12):bx(-5.98,5.98,H-.10,H,-5.45+i*1.0,-5.41+i*1.0,BKM,0)
        r_=random.Random(77);RD=E_(0xffecd0,0,4)   # a cloud of thin glowing rods over the hall
        for i in range(34):
            x=-2.6+r_.random()*5.2;z=.4+r_.random()*3.6;l=.3+r_.random()*.5;y=2.75+r_.random()*.55;cyl(.012,.012,l,RD,x,y,z,8,.002);tube([(x,y+l/2,z),(x,H,z)],.0025,BKM,4,1);cyl(.013,.013,.03,BRA,x,y+l/2+.01,z,8,0)
        area((0,2.9,2.2),4.5,3,40,TL)
    # grilles, smoke heads, cameras, speakers
    hc=H if not A_ else H-.28
    for x,z in((-3.2,-4),(3.2,-3.6),(-3.0,1.6),(3.4,2.6)):sprk(x,hc,z);dome(x+.5,hc,z+.4)
    for x,z in((-2.6,.2),(2.2,.2),(-2.6,4.4)):
        with at(x,hc-.03,z):lathe([(0,-.012),(.10,-.012),(.115,0),(.115,.03)],WPL,0,0,0,20)
# tactile paving: door → manned gate → stairs
def tac(k,x,z,ry=0):pic('tac_'+k,.298,.298,x,.0035,z,ry,-pi/2,rough=.6)
with grp(0):
    for i in range(16):tac('l',0,5.55-i*.3)
    tac('d',0,.75);[tac('l',.3+i*.3,.75,pi/2) for i in range(10)];tac('d',3.3,.75);[tac('l',3.3,.45-i*.3) for i in range(19)];tac('d',3.3,-5.25);[tac('l',3.0-i*.3,-5.25,pi/2) for i in range(14)];tac('d',-1.2,-5.25);[tac('d',-2.25+i*.3,-5.7) for i in range(8)];[tac('d',1.05+i*.3,-5.7) for i in range(4)];tac('l',-1.2,-5.55+.0) if 0 else None
# ================================================================ gates
def gate(x,k=0,s=(1,1)):
    with at(x,0,-2):
        loft([(.215,1.56,.09,0),(.215,1.56,.09,.05)],BKM,0,0,0,6);loft([(.20,1.56,.095,.05),(.20,1.56,.095,.90),(.19,1.545,.09,.915)],GB,0,0,0,7,cap=(0,0));loft([(.212,1.572,.10,.915),(.216,1.576,.102,.925),(.216,1.576,.102,.945),(.20,1.56,.095,.955)],GT,0,0,0,7,cap=(0,1))
        for q in(-1,1):
            box(.004,.008,1.30,GL,q*.1075,.905,0,0)
            box(.003,.030,1.16,BLKg,q*.1008,.62,0,0);box(.003,.022,1.16,BLKg,q*.1008,.30,0,0);[box(.003,.012,.012,M('flat',0x5a0c0c,.1),q*.1022,.62,-.5+j*.125,0) for j in range(9)]
            for t in(-1,1):   # the two flaps, folded back flat along the body
                box(.004,.44,.42,DG,q*.1005,.64,t*.40,.001);loft([(.030,.33,.014,.46),(.034,.345,.016,.48),(.034,.345,.016,.80),(.030,.33,.014,.82)],M('leat',0x2a2826,.5),q*.112,0,t*.39,3);box(.006,.33,.018,YEL if not E__ else BRA,q*.130,.64,t*.235,.002)
            [box(.003,.80,.004,DG,q*.1006,.47,z,0) for z in(-.66,0,.66)];box(.003,.09,.05,BLK,q*.1008,.16,.72 if q>0 else -.72,0)
        for t in(1,-1):
            if s[0 if t>0 else 1] is None:continue
            on=s[0 if t>0 else 1]
            with at(0,0,0,0 if t>0 else pi):
                box(.115,.115,.012,BLKg,0,.76,.779,.004);pic('ar_g' if on else 'ar_r',.098,.098,0,.76,.7862,e=(0,2.2))
                loft([(.17,.24,.03,0),(.17,.24,.03,.016),(.15,.22,.03,.024)],BLKg,0,.95,.60,4,rx=.13);pic('ic',.142,.142,0,.9765,.602,0,-pi/2+.13,rough=.12,e=(0,1.15))
                if k%3!=2:pic('slot',.15,.07,0,.9565,.36,0,-pi/2,rough=.3)
                box(.10,.004,.17,GT,0,.956,.15,.001);pic('gwarn',.13,0,0,.60,.7815)
GXS=[-4.5+.9*i for i in range(9)]
with grp(0):
    for i,x in enumerate(GXS):gate(x,i,((i%4!=3)+0,(i%4!=1)+0))
    gate(3.93,1,(1,1))
    for i in range(8):pic('fl_ic',.26,.40,GXS[i]+.45,.004,-.78,0,-pi/2,rough=.6) if i%4!=2 else None;i%4!=0 and pic('fl_ic',.26,.40,GXS[i]+.45,.004,-3.22,pi,-pi/2,rough=.6)
    # wide lane: taller two-leaf flaps in the accent colour; glass screen to the wall
    for x0,x1 in((X0,-4.62),):
        for x in(x0+.03,-5.2,x1):cyl(.02,.02,1.15,FRM,x,.575,-2,10)
        bx(x0,x1,1.13,1.165,-2.02,-1.98,FRM,.004);quad([(x0,.1,-2),(x1,.1,-2),(x1,1.13,-2),(x0,1.13,-2)],GLS);quad([(x1,.1,-2),(x0,.1,-2),(x0,1.13,-2),(x1,1.13,-2)],GLS);bx(x0,x1,.05,.09,-2.02,-1.98,FRM,.004)
    # the beam with its signs over the gates
    bx(X0,4.0,2.34,2.42,-2.05,-1.95,FRM,.006);[cyl(.018,.018,H-2.42,FRM,x,(H+2.42)/2,-2,10,0) for x in(-5.6,-2.75,1.35,3.8)];bx(X0+.1,3.9,2.332,2.341,-2.02,-1.98,LM,0);area((-1,2.32,-2),9.6,.04,26,TL)
    sign('s_gate',2.34,-4.25,2.65,-2,0,.10,'out_'+K_,0);sign('s_plat',2.34,2.6,2.65,-2,0,.10,'s_exit',0)
    with at(-.7,2.86,-2):   # frame of the departure board (its picture is live)
        box(3.34,.90,.14,BLK,0,0,0,.01);box(3.40,.03,.17,FRM,0,.455,0,.004);box(3.40,.03,.17,FRM,0,-.455,0,.004)
# ================================================================ ticket machines, flush in their wall
def tvm(z,k,x=XL,hd='hd_ok',scr='tvm'):
    with at(x,0,z,pi/2):
        box(.86,1.86,.05,GB,0,.95,.012,.006);box(.80,.10,.06,BLKg,0,1.80,.02,.004);pic(hd,.62,0,0,1.80,.0515,e=(0,1.9))
        quad([(-.40,.86,.17),(.40,.86,.17),(.40,1.02,.13),(-.40,1.02,.13)],M('stel',0xc9cdd0,.25,.9));prism([(0,.80),(.17,.82),(.17,.86),(.13,1.02),(.06,1.52),(.02,1.72),(0,1.72)],.80,M('flat',0xe2e5e6,.35),0,0,0,-pi/2) if 0 else None
        # sloping console: side profile (depth, height)
        prism([(.03,.78),(.165,.80),(.17,.86),(.135,1.0),(.055,1.50),(.03,1.53)],.80,M('flat',0xdfe2e4,.32) if not E__ else M('flat',0x3a3a3d,.35),0,0,0,-pi/2)
        t=math.atan2(.08,.50);box(.50,.385,.012,BLKg,-.10,1.245,.105,.004,r=(-t,0,0));pic(scr,.46,.35,-.10,1.2462,.1125,0,-t,rough=.08,e=(0,1.7))
        pic('ic',.12,.12,.28,1.31,.0975,0,-t,rough=.12,e=(0,1.0));box(.10,.12,.01,BLK,.28,1.13,.121,.003,r=(-t,0,0));[box(.018,.018,.006,LG,.253+a*.027,1.165-b*.027,.1235+b*.003,.002,r=(-t,0,0)) for a in range(3) for b in range(4)]
        pic('slots',.60,.157,-.06,.935,.1555,0,-math.atan2(.035,.14),rough=.3);pic('note',.60,0,0,.74,.0385)
        box(.62,.15,.02,BLKg,0,.60,.040,.006);box(.58,.11,.01,M('flat',0x050506,.3),0,.605,.048,.004);box(.60,.02,.06,GB,0,.525,.062,.006);box(.66,.36,.008,GB,0,.27,.038,.004);cyl(.012,.012,.008,DG,.27,.30,.045,10,0,r=(pi/2,0,0));box(.10,.03,.012,RED,-.33,1.62,.045,.004);box(.12,.045,.004,WPL,.29,1.62,.0385,.001)
        box(.012,1.86,.055,DG,.436,.95,.012,0)
with grp(0):
    for i in range(4):tvm(.1+i*.89,i,hd='hd_ok' if i<3 else 'hd_ic')
    bx(XL,XL+.02,1.92,2.0,-.5,3.3,TRM,.004);with_=0
    with at(XL,2.62,1.44,pi/2):box(3.5,1.06,.09,FRM,0,0,.045,.008);pic('fare',3.40,.988,0,0,.0915,rough=.2,e=(0,1.05))
    area((XL+.5,3.2 if H>3.6 else 3.15,1.4),.1,3.2,16,TL,(-.4,-1,0));sign('s_kippu',1.7,-4.32,2.62,3.72,0,.09,'s_kippu')
    # timetable frame (live picture) and a poster by the door
    with at(XL,1.62,4.42,pi/2):box(1.20,1.50,.035,FRM,0,0,.0175,.006)
    frame('po%d'%(0 if A_ else 2 if U_ else 6),.72,XL,1.62,5.42,pi/2,FRM,.022,0)
    # paid side: fare adjustment, posters
    bx(X0,-5.62,0,2.35,-5.35,-3.3,M('flat',0xdadddf,.4) if not E__ else M('flat',0x2b2b2e,.4),.01);[tvm(z,9,-5.62,'hd_se','seis') for z in(-4.78,-3.87)]
    sign('s_seisan',1.55,-5.55,2.62,-4.32,pi/2,.08,None,0);frame('po3',.66,X0,1.66,-2.75,pi/2,FRM,.022,0)
    for i,x in enumerate((-5.05,-4.1,-3.15)):frame('po%d'%[[1,4,7],[4,0,1],[5,4,6]][0 if A_ else 1 if U_ else 2][i],.70,x,1.72,Z0,0,FRM,.022,0)
    frame('nt0',.42,3.0,1.75,Z0,0,FRM,.018,0);frame('nt1',.42,3.55,1.75,Z0,0,FRM,.018,0)
    # way to the toilets
    sign('s_wc',1.5,4.55,2.55,-5.1,0,.08,'s_wc');
    with at(X1,0,-5.35,-pi/2):box(1.02,2.12,.05,FRM,0,1.06,.02,.004);box(.90,2.04,.03,M('hino',0xb68d5c,.4) if not E__ else M('flat',0x2a2a2c,.3),0,1.02,.035,.003);cyl(.012,.012,.5,CH,.36,1.05,.085,10,0);box(.22,.22,.008,NAV if 0 else M('flat',0x12233f,.4),0,1.62,.053,.002)
    # extinguisher box, emergency exit light
    with at(-2.95,0,Z0+.0):box(.30,.62,.16,RED,0,.55,.10,.01);box(.20,.36,.006,BLKg,0,.55,.182,.002)
    pic('exit',.62,0,0,min(H-.14,3.05),Z1-.10,pi,e=(0,1.0));bx(-.33,.33,min(H-.14,3.05)-.09,min(H-.14,3.05)+.09,Z1-.09,Z1-.04,DG,.004)
# ================================================================ staff window
OW=M('flat',0xe6ecef,.35) if Z_ else M('flat',0xeceae4,.4) if A_ else M('flat',0xe6dcc4,.45) if U_ else M('hino',0x8a6240,.42)
with grp(0):
    a,b=-4.6,.6;x=4.0
    bx(x,x+.10,0,1.0,a,b,OW,.004);bx(x,x+.10,2.16,H,a,b,OW,.002);bx(x+.1,X1,0,1.0,b-.10,b-.002,OW,0);bx(x+.1,X1,2.16,H,b-.10,b-.002,OW,0);bx(x+.1,X1,0,H,a+.002,a+.10,OW,0)
    bx(x-.22,x+.38,1.0,1.045,a+.9,b+.10,STN if not E__ else M('conc',0x3a3836,.2),.006);bx(x+.0,XR,1.0,1.045,b-.40,b+.20,STN if not E__ else M('conc',0x3a3836,.2),.006)
    [bx(x+.02,x+.08,1.0,2.16,z-.03,z+.03,FRM,.003) for z in(-3.7,-2.2,-.7,b-.05)];bx(x+1.0,x+1.1,1.0,2.16,b-.08,b-.02,FRM,.003);bx(x+.02,x+.08,1.0,2.16,a+.1,-3.7,OW,0)
    for z0,z1,y0 in((-3.7,-2.2,1.045),(-2.2,-.7,1.32),(-.7,b-.05,1.045)):quad([(x+.05,y0,z1),(x+.05,y0,z0),(x+.05,2.16,z0),(x+.05,2.16,z1)][::-1],GLS)
    quad([(x+.05,1.045,b-.05),(x+1.05,1.045,b-.05),(x+1.05,2.16,b-.05),(x+.05,2.16,b-.05)],GLS);bx(x+.03,x+.07,1.30,1.33,-2.2,-.7,FRM,.002)
    # inside
    flat(x+.1,X1,a+.1,b-.1,.004,1,M('vinl',0x9a9c9c,.5));wallZ(a,b,0,2.6,X1,-1,M('flat',0xe2e0d8,.6));flat(x+.1,X1,a+.1,b-.1,2.6,-1,M('flat',0xe8e8e4,.8));led(4.8,5.2,-3.4,-.6,2.59,46);wallX(x+.1,X1,1.0,2.6,a+.102,1,M('flat',0xe2e0d8,.6))
    bx(X1-.42,X1,0,.75,a+.2,b-.3,LG,.006);[bx(X1-.34,X1,y,y+.022,a+.2,b-.6,LG,.002) for y in(1.35,1.75)]
    for i in range(26):z=-4.2+i*.145;(i%9<7) and bx(X1-.30,X1-.04,1.372 if i%2 else 1.772,(1.372 if i%2 else 1.772)+.30,z,z+.07,[PBL,WPL,PGR,GRE,RED][(i*3)%5],.003)
    for z in(-3.2,-2.3):
        with at(X1-.22,.75,z,-pi/2):box(.52,.32,.018,BLK,0,.30,0,.006);pic('tvm' if z<-3 else 'lockp',.49,.29,0,.30,.0105,e=(0,1.1));box(.03,.16,.03,BLK,0,.08,-.02,.002);box(.22,.012,.16,BLK,0,.006,0,.003);box(.40,.02,.14,DG,0,.01,.20,.004)
    with at(5.35,0,-3.0,-.6):lathe([(.0,.44),(.21,.44),(.23,.46),(.22,.50),(0,.51)],M('clot',0x33465c,.9),0,0,0,18);cyl(.025,.025,.38,CH,0,.25,0,10);[tube([(0,.09,0),(math.cos(q)*.26,.05,math.sin(q)*.26)],.014,BLK,6,1) for q in np.arange(5)*2*pi/5];loft([(.36,.05,.02,.62),(.40,.06,.03,.70),(.36,.05,.02,1.0)],M('clot',0x33465c,.9),0,0,-.22,4)
    box(.24,.13,.18,WPL,4.22,1.11,-.15,.012,r=(0,.3,0));pic('ic',.11,.11,3.92,1.047,-1.45,-pi/2,-pi/2,e=(0,.8));pic('ask',.52,0,x-.002,.80,-1.45,-pi/2);box(.20,.15,.008,PAP,4.5,1.12,.44,.001,r=(-.3,0,0));pic('nt1',.12,0,4.75,1.14,.46,0,-.2)
    sign('s_mado',.98,4.52,2.38,b+.045,0,.07,None,0);sign('s_mado',1.3,x-.045,2.42,-1.45,-pi/2,.07,None,0)
# ================================================================ lockers in the right wall
with grp(0):
    with at(XR,0,1.30,-pi/2):   # local x to the right seen from the hall
        box(1.30,2.06,.03,FRM,0,1.04,.0,.004);box(1.24,1.98,.03,DG,0,1.05,.008,.002)
        for r in range(5):
            for c in range(3):pic('lockr',.33,.375,-.42+c*.345 if 0 else -.375+c*.345,.27+r*.39,.0245,rough=.35)
        box(.17,.42,.05,GB,.555 if 0 else .56,1.3,.02,.004);pic('lockp',.15,.10,.56,1.38,.0465,e=(0,1.2))
    sign('s_lock',1.2,XR-.04,2.36,1.30,-pi/2,.07,None,0)
# ================================================================ the kiosk, a niche in the right wall
KW=M('hino',0xb78d57,.42) if A_ else M('wood',0x6a4a30,.42) if U_ else M('flat',0x1c1b1a,.35)
with grp(0):
    k0,k1,kx=2.0,5.4,7.45;flat(XR,kx,k0,k1,.002,1,M('hino',0xa98458,.4) if not E__ else M('conc',0x5a5854,.3));flat(XR,kx,k0,k1,2.75,-1,M('flat',0xe8e6e0,.8) if not E__ else BKM);wallZ(k0,k1,0,2.75,kx,-1,KW);wallX(XR,kx,0,2.75,k0,1,KW);wallX(XR,kx,0,2.75,k1,-1,KW)
    bx(XR-.02,XR+.06,2.36,2.75,k0-.04,k1+.04,KW,.004);n='kio_'+K_;w=2.5;box(.05,w/PR[n][4]+.04,w+.04,BKM,XR-.045,2.56,3.7,.004);pic(n,w,0,XR-.0715,2.56,3.7,-pi/2,e=(0,1.0),rough=.25);[bx(XR-.03,XR+.06,0,2.75,z-.04,z+.04,KW,.004) for z in(k0,k1)]
    for z in(2.7,3.7,4.7):lathe([(.05,0),(.05,-.012),(.0,-.012)],E_(0xffe8c8,0,7),6.0,2.748,z,16);area((6.0,2.72,z),.1,.1,17,(1,.88,.74),(0,-1,0),0,2.4)
    bx(XR+.05,XR+.52,0,.98,k0+.04,4.55,KW,.006);bx(XR-.02,XR+.56,.98,1.02,k0+.02,4.6,STN if not E__ else M('conc',0x3a3836,.15),.006)
    with at(XR+.40,1.02,4.1,pi/2):box(.30,.05,.30,BLK,0,.025,0,.01);box(.30,.22,.02,BLK,0,.20,.0,.006,r=(-.3,0,0));box(.09,.03,.14,BLKg,-.30,.03,-.10,.006,r=(.3,0,0))
    if A_:
        # counter front: magazines in racks; counter top: sweets, rice balls; behind: drinks and snacks to the ceiling
        with at(XR+.03,0,3.3,-pi/2):
            for r,y in enumerate((.08,.36,.64)):
                box(2.3,.02,.13,LG,0,y,.055,.002);box(2.3,.05,.006,CH,0,y+.05,.118,.001)
                for i in range(12):pic(['mag0','mag1','mag10','mag11','mag2','mag3','mag4','mag5','mag6','mag7'][(i+r*4)%10],.175,.235,-1.05+i*.19,y+.135,.045+.02,0,-.18,rough=.3)
        with at(XR+.12,1.02,2.9,-pi/2):
            for r in range(3):box(1.3,.012,.13,WPL,0,.03+r*.07,.03-r*.13,.002);fill(['bx','oni','bx'][r],-.64,.64,.037+r*.07,.085-r*.13,1,r*5,.2)
        with at(kx-.40,0,3.7,-pi/2):shelving(-1.62,.55,.0,0,[.16,.50,.84,1.18,1.52,1.86],['bag','bag','bx','can','pet','bag'],.36,1,WPL,2,2)
        with at(kx-.10,0,2.55,-pi/2) if 0 else at(kx-.42,0,4.85,-pi/2):
            box(.98,2.1,.40,M('flat',0xe9ecee,.35),0,1.05,-.2,.01);box(.90,1.78,.30,M('flat',0xdfe6ea,.4),0,1.06,-.145,.004)
            for r in range(5):box(.86,.01,.28,WPL,0,.24+r*.345,-.14,0);fill('pet' if r%2 else 'can',-.42,.42,.245+r*.345,-.01,2,r*3,.3)
            box(.86,.03,.02,LEDs2,0,1.93,-.02,0);area((kx-.36,1.92,4.85),.05,.85,7,(1,1,1),(0,-1,0));quad([(-.46,.18,.012),(.46,.18,.012),(.46,1.95,.012),(-.46,1.95,.012)],GLS)
    elif U_:
        with at(kx-.02,0,3.7,-pi/2):
            box(3.3,2.3,.03,KW,0,1.15,.0,.002)
            for r in range(6):
                box(3.3,.025,.26,KW,0,.34+r*.36,.13,.002);[books('books',1.06,-1.08+c*1.08,.353+r*.36,.24,.27+(r+c)%2*.03) for c in range(3)]
            [box(.03,2.3,.26,KW,q,1.15,.13,.002) for q in(-1.64,-.54,.54,1.64)]
        with at(XR+.03,0,3.3,-pi/2):
            for r,y in enumerate((.10,.42,.70)):box(2.3,.02,.14,KW,0,y,.055,.002);[pic(['mag2','mag3','mag5','mag6','mag7','mag1'][(i*3+r)%6],.18,.24,-1.02+i*.205,y+.135,.07,0,-.2,rough=.3) for i in range(11)]
    else:
        frame('menu',.95,kx,1.75,2.85,-pi/2,BRA,.02,0)
        [bx(kx-.24,kx,y,y+.03,3.5,5.2,M('hino',0xb68d5c,.4),.004) for y in(1.35,1.72)];[lathe([(.0,0),(.038,0),(.042,.10),(.04,.12),(.0,.125)],[CER,CERk,BRA][(i//4)%3],kx-.13,1.38+(i%2)*.37,3.6+i*.075,12) for i in range(20)]
        bx(kx-.5,kx,0,.92,k0+.1,k1-.1,KW,.006);bx(kx-.52,kx,.92,.95,k0+.1,k1-.1,M('conc',0x3a3836,.15),.004)
        frame('dig1',.42,XR-.0,1.35,5.70,-pi/2,BRA,.015,0) if 0 else None
    if not A_:   # espresso machine, grinder, cups, pastry case
        with at(XR+.30 if U_ else kx-.26,1.02 if U_ else .95,3.15 if U_ else 3.0,-pi/2):
            loft([(.62,.40,.05,0),(.62,.40,.05,.06)],BKM,0,0,0,4);loft([(.60,.30,.05,.06),(.62,.34,.06,.12),(.62,.38,.07,.38),(.58,.34,.06,.42)],GB if not E__ else SS,0,0,-.02,5);[cyl(.032,.032,.05,CH,q,.20,.17,14) for q in(-.16,.16)];[tube([(q,.18,.17),(q,.17,.30)],.012,BLK,8,1) for q in(-.16,.16)];box(.50,.012,.16,CH,0,.066,.12,.002);[lathe([(0,0),(.03,0),(.036,.055),(.033,.055),(.028,.006),(0,.006)],CER,-.22+i*.075,.42,-.02+(i%2)*.06,12) for i in range(7)]
        with at(XR+.30,1.02,2.55,-pi/2):
            box(.80,.02,.34,BKM,0,.01,0,.003);quad([(-.4,.02,.17),(.4,.02,.17),(.4,.34,.13),(-.4,.34,.13)],GLS);quad([(-.4,.34,.13),(.4,.34,.13),(.4,.34,-.17),(-.4,.34,-.17)],GLS);box(.80,.012,.30,WPL,0,.18,-.01,.002)
            for i in range(9):blob(.036,M('flat',[0xc88a42,0xb87430,0xd8a45c][i%3],.5),-.33+i*.082,.055,.04+(i%2)*.04,(1.25,.62,.8),i,.18,8,5);lathe([(0,0),(.034,0),(.040,.02),(.034,.03),(0,.032)],M('flat',[0xf0d890,0xc84a3a,0x6a3a20][i%3],.4),-.33+i*.082,.187,.02+(i%2)*.05,12)
    [lathe([(0,0),(.03,0),(.036,.09),(.038,.095),(0,.10)],WPL,XR+.12,1.02,4.36+i*.085,12) for i in range(2)]
# ================================================================ street front
with grp(0):
    frontglass(X0+.8 if 1 else X0,XR,Z1,H,[(-1.15,1.15)],fr=FRM,trans=2.42,mull=1.35)
    bx(-1.2,1.2,0,.010,4.75,5.85,M('clot',0x3a3835,.95),.003)
    sign('out_'+K_,2.6,0,2.62,Z1-.20,pi,.08,None,0) if H>3.6 else sign('out_'+K_,2.2,0,2.60,Z1-.20,pi,.08,None,0)
    for s in(-1,1):   # digital posters either side of the doors
        with at(s*1.95,0,5.35,pi):
            box(.66,2.02,.13,BKM,0,1.01,0,.015);pic('dig0' if not E__ else 'dig1',.58,1.044,0,1.22,.0665,e=(0,1.5),rough=.08);box(.76,.02,.34,BKM,0,.01,0,.004)
        with at(s*3.35,0,5.30,pi):
            sm=M('hino',0xbd9058,.4) if A_ else M('hino',0xa87a48,.42) if U_ else LEA
            if E__:loft([(1.6,.5,.05,.30),(1.62,.52,.06,.34),(1.62,.52,.06,.42),(1.56,.46,.05,.45)],sm,0,0,0,4);box(1.6,.03,.48,BRA,0,.285,0,.003)
            else:[box(1.7,.035,.082,sm,0,.43,-.2+i*.1,.006,'x') for i in range(5)]
            [box(.05,.40,.42,FRM if not A_ else BKM,q*.65,.20,0,.004) for q in(-1,1)]
    with at(-2.75 if 0 else XR,0,0):pass
    if U_:
        frame('amap',.80,XR,1.62,5.72,-pi/2,FRM,.02,0) if 0 else None
        plant(-4.75,5.45,1.5,2,4,pot=M('ston',0x8a4a38,.6));plant(4.6,5.55,1.6,1,7,pot=M('ston',0x8a4a38,.6))
    if E__:plant(-4.72,5.5,2.2,0,3,pot=M('ston',0x2a2a2c,.4),r=.24);plant(4.62,5.55,2.0,1,5,pot=M('ston',0x2a2a2c,.4),r=.24)
    if A_:plant(4.62,5.6,1.7,1,5,pot=M('ston',0xd8d2c6,.5),r=.2);plant(-4.75,5.55,1.5,2,2,pot=M('ston',0xd8d2c6,.5),r=.18)
if Z_:   # beyond the doors: the glazed passage to the terminal, with its moving walks
    with grp(0):
        Q1=14.6;P0,P1=-5.2,5.1;CH_=3.5;PNL=M('flat',0xf1f3f4,.4);fl(P0,P1,Z1,Q1,-.001,FLR,FS);wallX(P0,P1,CH_-.02,H+.1,Z1+.02,1,PNL);wallX(P0,P1,0,CH_,Q1,-1,M('flat',0x23495e,.35));flat(P0,P1,Z1,Q1,CH_,-1,PNL)
        for s,x in((1,P0),(-1,P1)):wallZ(Z1,Q1,0,.45,x,s,PNL);wallZ(Z1,Q1,2.85,CH_,x,s,PNL);wallZ(Z1,Q1,.45,2.85,x-s*.10,s,E_(0xcfe2ee,1,1.1));[bx(x-.06,x+.06,.40,2.9,z-.035,z+.035,ALU,.004) for z in np.arange(Z1+.1,Q1,1.4)];bx(x-.07,x+.07,.43,.47,Z1,Q1,ALU,.004);area((x+s*.15,1.6,(Z1+Q1)/2),8,2.2,170,(1,1,1),(s,-.2,0),1)
        for x in(-2.6,0,2.5):bx(x-.06,x+.06,CH_-.03,CH_-.004,Z1+.3,Q1-.2,LM,.003);area((x,CH_-.05,(Z1+Q1)/2),.12,8,70,TL)
        for x in(-3.4,3.3):   # moving walks
            bx(x-.50,x+.50,.0,.010,Z1+1.4,Q1-1.2,DG,0);[bx(x-.48,x+.48,.010,.013,z,z+.012,LG,0) for z in np.arange(Z1+1.5,Q1-1.3,.10)];bx(x-.55,x+.55,.0,.014,Z1+.9,Z1+1.4,SS,.002)
            for s in(-1,1):
                X=x+s*.60;bx(X-.09,X+.09,0,.22,Z1+1.1,Q1-1.2,SS,.02);quad([(X,.2,Z1+1.1),(X,.2,Q1-1.2),(X,.92,Q1-1.2),(X,.92,Z1+1.1)],GLS);quad([(X,.2,Q1-1.2),(X,.2,Z1+1.1),(X,.92,Z1+1.1),(X,.92,Q1-1.2)],GLS);tube([(X,.18,Z1+1.0),(X,.40,Z1+.82),(X,.72,Z1+.84),(X,.93,Z1+1.1),(X,.95,Q1-1.2)],.032,BLK,8,4)
        for i,k in enumerate(('po0','po2','po7')):x=-1.9+i*1.9;box(1.06,1.56,.05,FRM,x,1.55,Q1-.03,.006);pic(k,1.0,1.5,x,1.55,Q1-.058,pi,e=(0,1.1))
        with at(0,2.92,Z1+3.2,pi):sign('out_stK',2.9,0,0,0,0,.10,'s_exit',0);[cyl(.011,.011,.45,FRM,q,.42,0,8,0) for q in(-1,1)]
# ================================================================ stairs and escalator (its steps are live)
n,rise,run=18,.2,.309;th=math.atan2(rise,run);SL=n*math.hypot(rise,run);zT=Z0-n*run;yT=n*rise;ZE=-12.8;cH=H+(Z0-ZE)*math.tan(th)
STP=M('conc',0xc4bfb4,.5) if A_ else M('conc',0xb0a698,.6) if U_ else M('conc',0x8f8a82,.4);NOS=M('flat',0xe0a81a,.5)
with grp(0):
    for i in range(n):z=Z0-i*run;bx(-2.5,-.05,i*rise,(i+1)*rise,z-run-.02,z,STP,.003);bx(-2.45,-.10,(i+1)*rise-.002,(i+1)*rise+.004,z-.055,z-.008,NOS,.001)
    bx(-2.6,2.6,yT-.2,yT,ZE,zT-.01,STP,0);SW=WAL
    for x,s in((-2.565,1),(2.565,-1)):
        P=[(x,0,Z0),(x,0,ZE),(x,cH,ZE),(x,H,Z0)];t=TS[SW['tex']];U=[(p[2]/t,p[1]/t) for p in P];q=[0,1,2,3] if s<0 else [3,2,1,0];quad([P[i] for i in q][::-1],SW,[U[i] for i in q][::-1])
    CSm=M('hino',0xc79a62,.42) if A_ else M('flat',0xe6e5e0,.85) if U_ else BKM;L2=(Z0-ZE)/math.cos(th)
    quad([(-2.55,H,Z0),(2.55,H,Z0),(2.55,cH,ZE),(-2.55,cH,ZE)][::-1],CSm);quad([(-2.55,H,Z0),(2.55,H,Z0),(2.55,cH,ZE),(-2.55,cH,ZE)],CSm)
    with at(0,H,Z0,0,1,th):   # slope-aligned, -z runs up
        for x in(-1.25,1.5):box(.10,.03,L2-.3,LM,x,-.02,-L2/2,.003,'z')
        if A_:[box(.05,.14,L2,M('hino',[0xb98a50,0xc79a62][i%2],.42),-2.4+i*.4,-.07,-L2/2,.003,'z') for i in range(13)]
    for x in(-1.25,1.5):p=np.array([x,(H+cH)/2-.06,(Z0+ZE)/2]);area(tuple(p),.1,L2-.4,70,TL,(0,-math.cos(th),math.sin(th)*0+.0))
    wallX(-2.6,2.6,yT-.2,cH+.1,ZE,1,SW);w=3.3;box(w+.1,w/4+.1,.10,DG,0,yT+2.0,ZE+.06,.008);pic('name_'+K_,w,0,0,yT+2.0,ZE+.112,e=(0,1.1))
    rl=M('stel',0xc9cccd,.22,.95) if not E__ else BRA
    with at(0,0,Z0,0,1,th):
        hc=.95*math.cos(th);LL=SL+.35
        for x in(-2.45,-.08):
            box(.045,.045,LL,rl,x,hc,-LL/2,.018,'z');box(.03,.03,LL,rl,x,hc*.72,-LL/2,.012,'z');[cyl(.014,.014,hc,rl,x,hc/2,-k*math.hypot(rise,run)-.1,8,0) for k in range(0,n+1,4)]
        for x in(.96,2.04):   # balustrades: glass, black rail, steel skirt
            quad([(x,.16,0),(x,.16,-LL),(x,.90,-LL),(x,.90,0)],GLS);box(.075,.05,LL,BLK,x,.92,-LL/2,.02,'z');box(.09,.022,LL,SSr,x,.885,-LL/2,.004,'z');box(.10,.24,LL,SSr,x,.09,-LL/2,.004,'z')
            box(.30 if x>1.5 else .84,.03,LL,SS,x+.26 if x>1.5 else x-.52,.18,-LL/2,.004,'z')
        box(2.6,.05,SL+.2,DG,1.25,-.33,-SL/2,0,'z');box(.03,.52,LL,OW,.10,-.08,-LL/2,.002,'z')
    for x in(.96,2.04):   # rounded newels at the foot
        prism([(-.42+.0,.10),(.0,.10),(.0,.86)]+[(.0,.90)]+[(-.20+.22*math.cos(q),.66+.0+.24*math.sin(q)) for q in np.linspace(.9,3.0,8)][::1] if 0 else [(0,.05),(.52,.05),(.60,.30),(.60,.62),(.52,.84),(.36,.93),(0,.93)],.02,GLS,x,0,Z0,-pi/2)
        tube([(x,.95,Z0-.10),(x,.945,Z0+.34),(x,.86,Z0+.53),(x,.66,Z0+.62),(x,.40,Z0+.62),(x,.18,Z0+.52),(x,.10,Z0+.30)],.030,BLK,10,5);bx(x-.06,x+.06,0,.20,Z0-.1,Z0+.60,SSr,.02);cyl(.022,.022,.012,RED,x-.062,.40 if 0 else .13,Z0+.42,12,0,r=(0,0,pi/2))
    bx(1.0,2.0,0,.012,Z0-.12,Z0+.72,SS,.002);[box(.90,.004,.012,DG,1.5,.0135,Z0+.05+i*.05,0) for i in range(12)];bx(1.0,2.0,yT-.0,yT+.012,zT-.65,zT+.1,SS,.002)
area((0,yT+2.4,-11.9),3.5,1.2,30,TL)
None if Z_ else area((0,min(H,3.2)/2,Z1+.12),10,3,110,(1,1,1),(0,-.15,-1),1);area((0,yT+2.9,-12.4),4.6,1.0,70,(1,1,1),(0,-.7,1),1)
STAND=dict(rect=(-4.75,4.75,-5.5,5.2),obst=[(3.8,6,-4.7,.7),(-5.1,3.9,-2.9,-1.1),(-4.4,-1.5,4.95,6),(1.5,4.4,4.95,6)],extra=[(-.45,-2),(-5.3,-2.6),(4.9,-5.2),(3.35,-2),(-2.3,-5.7),(0,-6.4),(-1.2,-8),(0,5.5),(-4.0,-.6)])
OUT_=(0,1.55,6.4) if not Z_ else None;PROBE=(-.4,1.6,1.4);BOUNDS=(-6,0,-6,6,H,6)
VIEWS={'a':((0,1.6,4.6),(-.2,1.5,-3)),'b':((2.6,1.6,2.8),(-4.9,1.3,.9)),'c':((-3.6,1.6,.2),(4.6,1.4,2.2)),'d':((-3.6,1.6,-4.6),(2.0,1.3,4)),'e':((1.9,1.65,-.2),(-.6,.8,-2.6)),'f':((.6,1.6,-3.4),(-.3,2.2,-9))}
