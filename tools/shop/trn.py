# the train of the line: two joined cars, stainless with a blue band. x along the car, floor at y 0, z ±1.45 the sides; doors, displays and the
# gangway door are live
from deco import *
DX=[-12.6,-7.8,-3,3,7.8,12.6];L=15.6;W=1.49;WI=1.40;DW=.65
seg=[];x0=-L+.12
for d in DX+[L+.53]:
    if d-DW-x0>.05:seg.append((x0,d-DW))
    x0=d+DW
INS=M('stel',0xc3c7ca,.42,.55);INd=M('stel',0x8f9498,.45,.55);BLUE=M('flat',0x1a5fc0,.35);YL=M('flat',0xf2c21b,.4);BK=M('flat',0x17191c,.35);UND=M('flat',0x3c3f43,.7)
LIN=M('flat',0xece8de,.45);LIN2=M('flat',0xdcd7ca,.5);CEI=M('flat',0xf1f0ec,.55);PIPE=M('stel',0xd2d5d7,.18,.95);LM=E_(0xf6faff,0,4.2);TL=(.97,.985,1)
FLO=M('vinl',0x8c8f94,.42);MOQ=M('clot',0x27498c,.95);MOB=M('clot',0x203c78,.95);PRI=M('clot',0xb8502c,.95);PRB=M('clot',0x9a4224,.95)
def P4(p,m,s=1):quad(p if s>0 else p[::-1],m)
def side(a,b,y0,y1,z,s,m):   # a wall sheet at z looking towards s
    P4([(a,y0,z),(b,y0,z),(b,y1,z),(a,y1,z)],m,s)
WY0,WY1=.94,1.96            # window opening
with grp(0):
    # ------------------------------------------------ outside skin
    for s in(-1,1):
        z=s*W
        for a,b in seg:
            box(b-a,1.86,.012,INS,(a+b)/2,.00,z,.001,'x');box(b-a,.42,.012,INS,(a+b)/2,2.17,z,.001,'x')
            n=max(1,round((b-a)/1.35));w=(b-a)/n
            [box(.07,WY1-WY0,.012,INS,a+i*w if 0<i<n else a+.035 if i==0 else b-.035,(WY0+WY1)/2,z,0) for i in range(n+1)]
            for i in range(n):
                p,q=a+i*w+.035,a+(i+1)*w-.035;[box(q-p,.025,.03,BK,(p+q)/2,y,z,0) for y in(WY0+.012,WY1-.012)];[box(.025,WY1-WY0,.03,BK,x,(WY0+WY1)/2,z,0) for x in(p+.012,q-.012)];side(p,q,WY0,WY1,z,1,GLS);side(p,q,WY0,WY1,z-.004*s,-1,GLS)
            [box(b-a,.006,.006,INd,(a+b)/2,y,z+s*.008,0) for y in(-.72,-.60,-.48,-.36,-.24,-.12)]
            box(b-a,.17,.005,BLUE,(a+b)/2,.72,z+s*.0075,0);box(b-a,.035,.005,YL,(a+b)/2,.605,z+s*.0075,0);box(b-a,.10,.005,BLUE,(a+b)/2,2.20,z+s*.0075,0)
        for d in DX:
            box(1.3,.90,.012,INS,d,-.47,z,.001);box(1.3,.34,.012,INS,d,2.21,z,.001);box(1.3,.03,.09,PIPE,d,-.015,s*1.455,.004);box(1.3,.10,.005,BLUE,d,2.20,z+s*.0075,0);[box(.035,2.05,.03,INd,d+q*.655,1.02,z+s*.003,.004) for q in(-1,1)];box(1.34,.03,.05,INd,d,2.06,z+s*.012,.004);cyl(.035,.035,.05,M('flat',0xc86a18,.3),d,2.36,z+s*.02,12,.01,r=(pi/2,0,0))
        for x in(-10.2,10.2):pic('mnno',.62,0,x,.42 if 0 else .30,z+s*.0076,0 if s>0 else pi)
        tube([(-L,2.47,s*1.50),(L,2.47,s*1.50)],.025,INd,6,1);box(2*L,.12,.03,INd,0,-.93,s*1.47,.006)
    # roof with rounded shoulders, coolers, vents, pantograph
    A=np.linspace(0,pi/2,6);pr=[(1.49-.22+.22*math.cos(a),2.40+.17*math.sin(a)) for a in A];pr=pr+[(0,2.62)]+[(-p,q) for p,q in pr[::-1]]
    def roof(u,v):
        i=v*(len(pr)-1);k=min(int(i),len(pr)-2);f=i-k;return(-L-.02+(2*L+.04)*u,pr[k][1]*(1-f)+pr[k+1][1]*f,pr[k][0]*(1-f)+pr[k+1][0]*f)
    surf(roof,8,len(pr)-1,M('flat',0xa9adb0,.6),(2*L,3.4))
    for x in(-8,8):
        loft([(3.1,1.8,.12,2.58),(3.1,1.8,.12,2.86),(2.9,1.6,.12,2.94)],M('flat',0x9a9fa3,.6),x,0,0,3);[cyl(.36,.36,.015,BK,x+q*.75,2.947,0,20,0) for q in(-1,1)];[box(.9,.10,.01,BK,x+q,2.72,t*.905,0) for q in(-1,0,1) for t in(-1,1)]
    for q in(-1,1):tube([(3.4,2.72,q*.45),(4.5,3.45,q*.30),(3.7,4.42 if 0 else 4.30,q*.20)],.022,UND,6,1)
    tube([(3.7,4.42,-.95),(3.7,4.52 if 0 else 4.50,-.6),(3.7,4.52 if 0 else 4.50,.6),(3.7,4.42,.95)],.022,BK,6,2);box(1.5,.12,1.2,UND,3.6,2.68,0,.01)
    # ------------------------------------------------ underfloor
    rr=random.Random(3);x=-11.0
    while x<11:
        w=rr.uniform(.7,1.9)
        if abs(x+w/2)>.9:
            for s in(-1,1):h=rr.uniform(.36,.56);box(w,h,.75,[UND,M('flat',0x55595d,.6),M('flat',0x2f3134,.7)][rr.randrange(3)],x+w/2,-.98-h/2+.02 if 0 else -.95-h/2+.10,s*.92,.012);[box(.012,h*.8,.004,BK,x+w*t,-.95-h/2+.10,s*1.297,0) for t in(.33,.66)]
        x+=w+rr.uniform(.08,.35)
    box(2*L-.2,.10,2.7,UND,0,-.90 if 0 else -.92,0,0)
    # wheels stand on the rail head (y -.90): the car body sits low over them
    for c in(-12.9,-3.2,3.2,12.9):
        for s in(-1,1):
            box(2.3,.14,.10,UND,c,-.60 if 0 else -.72,s*.80,.02)
    # ------------------------------------------------ ends (cabs)
    for s in(-1,1):
        X=s*(L+.0)
        with at(X,0,0,pi/2 if s>0 else -pi/2):   # local +z = forwards
            # front: a black mask, curved outwards a little
            def face(u,v):
                x=-1.49+2.98*u;y=-.95+3.42*v;return(x,y,.02+.30*(1-(x/1.49)**2)**.8*1.0-.10*max(0,(y-.9)/1.57)**2)
            def patch(x0,x1,y0,y1,m,o=0,nu=10,nv=5):surf(lambda u,v:(lambda p:(p[0],p[1],p[2]+o))(face((x0+(x1-x0)*u+1.49)/2.98,(y0+(y1-y0)*v+.95)/3.42)),nu,nv,m,(x1-x0,y1-y0))
            patch(-1.49,1.49,-.95,.86,INS);patch(-1.49,1.49,.86,2.47,M('flat',0x101215,.12));patch(-1.49,1.49,.60,.86,BLUE,.004,12,1);patch(-1.49,1.49,.545,.60,YL,.004,12,1);patch(-1.30,-.46,1.04,1.98,M('flat',0x2b3a46,.05),.006);patch(-.36,.36,1.04,1.98,M('flat',0x2b3a46,.05),.006,6);patch(.46,1.30,1.04,1.98,M('flat',0x2b3a46,.05),.006)
            for q in(-1,1):
                patch(q*1.02-.24,q*1.02+.24,.28,.44,M('flat',0x15171a,.1),.006,5,1)
                for k,e in((-.11,E_(0xf4f8ff,0,6)),(.10,E_(0xf4f8ff,0,6))):p=face((q*1.02+k+1.49)/2.98,(.36+.95)/3.42);cyl(.052,.052,.02,e,p[0],p[1],p[2]+.012,16,.003,r=(pi/2,0,0))
                tube([(q*.9,1.03,face(.8,.6)[2]+.01),(q*.62,1.55,face(.7,.7)[2]+.03)],.010,BK,6,1)
            box(.012,2.4,.02,BK,-.41,.86,face(.36,.5)[2]+.004,0) if 0 else None
            loft([(2.6,.35,.10,-1.18),(2.75,.45,.12,-.93)],M('flat',0x5a5f64,.6),0,0,.10,4);box(.26,.26,.5,UND,0,-.72,.42,.03);cyl(.10,.10,.10,BK,0,-.72,.70,14,.01,r=(pi/2,0,0))
            surf(lambda u,v:(-1.49+2.98*u,2.47+.15*(1-(2*u-1)**4),face(u,1)[2]*(1-v)-.02*v),12,2,M('flat',0xa9adb0,.6),two=1)
            P4([(-1.49,-.95,-.0),(1.49,-.95,-.0),(1.49,-.95,.3),(-1.49,-.95,.3)],UND,-1) if 0 else None
    # joint between the two cars, seen from outside
    for s in(-1,1):box(.34,3.2,.016,BK,0,.76,s*1.497,.002);[box(.02,3.2,.02,UND,-.12+i*.06,.76,s*1.507,.004) for i in range(5)]
    box(.34,.05,2.9,BK,0,2.62,0,.01)
    # ------------------------------------------------ inside: floor, lining, ceiling
    def fl(x0,x1,z0,z1,y,m):t=TS[m['tex']];P=[(x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0)];quad(P,m,[(p[0]/t,p[2]/t) for p in P])
    for i in range(12):a=-L+.1+i*(2*L-.2)/12;fl(a,a+(2*L-.2)/12,-1.43,1.43,0,FLO)
    for s in(-1,1):
        for d in DX:
            bx(d-.62,d+.62,.0,.003,min(s*1.10,s*1.40),max(s*1.10,s*1.40),M('flat',0xe2b21e,.55),0);[box(1.2,.003,.012,M('flat',0xc79a10,.6),d,.0042,s*(1.14+i*.04),0) for i in range(7)]
        z=s*WI
        for a,b in seg:
            side(a,b,.0,WY0,z,-s,LIN);side(a,b,WY1,2.10,z,-s,LIN);n=max(1,round((b-a)/1.35));w=(b-a)/n
            for i in range(n+1):
                x=a+i*w;p,q=(x-.045,x+.045) if 0<i<n else (a,a+.055) if i==0 else (b-.055,b);side(p,q,WY0,WY1,z,-s,LIN2)
            bx(a,b,WY0-.02,WY0+.012,min(z-s*.03,z+s*.075),max(z-s*.03,z+s*.075),M('flat',0xd5d2c8,.4),.006);bx(a,b,WY1-.012,WY1+.02,min(z-s*.02,z+s*.075),max(z-s*.02,z+s*.075),LIN2,.004)
            for i in range(n):   # roller blind boxes, one or two pulled down a little
                p,q=a+i*w+.05,a+(i+1)*w-.05
                h=[.05,.05,.30,.05,.22][(i*3+int(abs(a)*2)+(s>0))%5];box(q-p,h,.006,M('clot',0xcfc7b4,.95),(p+q)/2,WY1-h/2,z+s*.045,0);box(q-p,.02,.016,PIPE,(p+q)/2,WY1-h,z+s*.045,.004)
            [bx(e-.004 if k else e,e if k else e+.004,0,2.1,min(z,s*W),max(z,s*W),LIN2,0) for k,e in((0,a),(1,b))]
        for d in DX:   # over the doors: display box, map
            bx(d-DW,d+DW,2.02,2.36,min(s*1.36,s*1.48),max(s*1.36,s*1.48),LIN,.006);bx(d-.56,d+.02,2.075,2.325,min(s*1.345,s*1.362),max(s*1.345,s*1.362),BK,.004);pic('lmap',.52,0,d+.33,2.20,s*1.3585,pi if s>0 else 0,rough=.3,e=(0,.5))
            [bx(d+q*.66-.012,d+q*.66+.012,0,2.05,min(s*1.38,s*1.44),max(s*1.38,s*1.44),PIPE,.004) for q in(-1,1)]
        # sloped cove above the windows with framed cards, then the ceiling
        cv=lambda u,v:(-L+.1+(2*L-.2)*(1-u if s>0 else u),2.08+.27*v,s*(1.40-.24*v*v));surf(cv,1,5,CEI,(2*L,.36))
        for j,(a,b) in enumerate(seg):
            n=int((b-a-.1)/.46);t=math.atan2(.12,.27)
            for i in range(n):
                x=(a+b)/2+(i-(n-1)/2)*.46;k=(i*5+j*3+(s>0)*4)%12
                with at(x,2.195,s*1.345,pi if s>0 else 0,1,.30):box(.43,.20,.005,PIPE,0,0,0,0);pic(f'nk{k}',.41,.182,0,0,.0045,rough=.25)
    flat(-L+.1,L-.1,-1.17,1.17,2.35,-1,CEI)
    for s in(-1,1):
        bx(-L+.3,L-.3,2.318,2.352,min(s*.50,s*.62),max(s*.50,s*.62),LM,.010);[bx(-L+.3,L-.3,2.328,2.352,min(a_,b_),max(a_,b_),PIPE,.003) for a_,b_ in((s*.485,s*.50),(s*.62,s*.635))]
        area((0,2.30,s*.56),2*L-.7,.12,150,TL)
    bx(-L+.3,L-.3,2.305,2.35,-.17,.17,M('flat',0xdedcd6,.5),.012);[bx(-L+.3,L-.3,2.302,2.307,q-.012,q+.012,BK,0) for q in(-.09,-.03,.03,.09)]
    for i in range(-14,15):abs(i)>0 and box(.004,.003,2.3,M('flat',0xbab8b0,.7),i*1.05,2.3495,0,0)
    # hanging cards down the middle
    for i in range(16):
        x=-13.9+i*1.85
        if abs(x)<.35:continue
        box(.02,.02,.60,PIPE,x,2.262,0,.004);[pic(f'nk{(i*5+(q>0)*3)%12}',.56,.398 if 0 else .37,x+q*.0035,2.065 if 0 else 2.07,0,q*pi/2,rough=.35) for q in(-1,1)]
    # ------------------------------------------------ seats, screens, poles, racks, straps
    ns=[]
    for a,b in seg:ns+=[(a,-.2),(.2,b)] if a<-.2 and b>.2 else [(a,b)]
    for s in(-1,1):
        for a,b in ns:
            w=b-a
            if w<.55:continue
            pr_=a<-14 or b>14;C,Bk=(PRI,PRB) if pr_ else (MOQ,MOB);x0,x1=a+.09,b-.09;n=max(1,int((x1-x0)/.47));q=(x1-x0)/n
            with at(0,0,0,0 if s<0 else pi):   # local: seat faces +z, wall at -1.40
                f=(lambda x:x) if s<0 else (lambda x:-x)
                bx(*sorted((f(x0),f(x1))),.13,.33,-1.40,-1.02,M('flat',0xb9bbb8,.5),.02);bx(*sorted((f(x0),f(x1))),.14,.32,-1.018,-1.012,M('flat',0x6b6e70,.5),0)
                for i in range(n):
                    c=f(x0+(i+.5)*q);ww=q-.006
                    surf(lambda u,v:(c+(u-.5)*ww,.505-.022*math.sin(pi*u)*math.sin(pi*min(1,v*1.2))-.075*max(0,(.12-v)/.12)**2+.018*(1-v),-.90-.44*v),5,6,C,(ww,.5));surf(lambda u,v:(c+(u-.5)*ww,.35+.10*v,-.885-.012*v),1,1,C,(ww,.1))
                    surf(lambda u,v:(c+(u-.5)*ww,.50+.46*v,-1.30-.055*v+.020*(1-math.sin(pi*u))*(v>.0)*1.0-.02*(v>.9)),4,5,Bk,(ww,.46))
                bx(*sorted((f(x0),f(x1))),.945,.985,-1.40,-1.31,LIN2,.012)
                # rack
                if w>1.2:
                    for z_ in(-1.36,-1.24,-1.12,-1.02):tube([(f(x0+.02),1.80 if 0 else 1.985 if 0 else 1.90,z_),(f(x1-.02),1.90,z_)],.009,PIPE,6,1)
                    for t in np.linspace(x0+.05,x1-.05,max(2,int(w/1.1)+1)):box(.022,.035,.40,PIPE,f(t),1.885,-1.20,.005)
                for e,k in((a+.055,1),(b-.055,-1)):   # end screens with a curved rail
                    if abs(e)<.5:continue
                    X=f(e);bx(X-.018,X+.018,.12,1.02,-1.39,-.90,M('flat',0xd9d6cc,.35),.012);P4([(X,1.02,-1.36),(X,1.02,-.93),(X,1.46,-.93),(X,1.46,-1.36)],GLS);tube([(X,1.02,-.90),(X,1.48,-.90),(X,1.50,-1.0),(X,1.50,-1.38)],.014,PIPE,8,3)
                    tube([(X,.10,-.88),(X,1.2,-.88),(X,1.7,-.80),(X,2.33,-.76)],.0165,PIPE,8,3)
                if w>2.6:
                    for t in(1/3,2/3):x=f(a+w*t);tube([(x,.50,-.90),(x,1.0,-.80),(x,1.7,-.78),(x,2.33,-.76)],.0165,PIPE,8,3)
                if pr_:pic('pri',.42,0,f((a+b)/2),1.75 if 0 else 2.0,-1.375,0) if 0 else None
        tube([(-L+.5,2.02,s*.74),(L-.5,2.02,s*.74)],.0145,PIPE,8,1)
        for x in np.arange(-14.7,14.8,.42):
            if min(abs(x-d) for d in DX)<.4 or abs(x)<.35:continue
            pm=M('flat',0xe8882a,.4) if abs(x)>14.2 else M('flat',0xf3f2ec,.35);box(.030,.17,.006,M('flat',0xe9e7de,.6),x,1.925,s*.74,0);box(.036,.03,.036,WPL,x,2.02,s*.74,0);tube([(x,1.785+.058*math.cos(a),s*.74+.058*math.sin(a)) for a in np.linspace(0,2*pi,10)],.0085,pm,4,1,False)
        tube([(-L+.5,2.02,s*.74),(-L+.5,2.34,s*.74)],.0145,PIPE,8,1)
    # door-side signs and buttons
    for s in(-1,1):
        for i,d in enumerate(DX):
            with at(d+.745 if 0 else d+(.70 if s<0 else -.70),1.42,s*1.399,0 if s<0 else pi):i%2==0 and (box(.10,.14,.02,RED,0,0,.008,.004),pic('sos',.095,.13,0,0,.0192))
    for x in(-15.0 if 0 else -14.0,14.0):0
    # ------------------------------------------------ partition at the joint (its door slides, live) and the cab walls
    for q in(-1,1):
        X=q*.07
        for s in(-1,1):
            z0,z1=sorted((s*.44,s*1.40));P=[(X,0,z1),(X,0,z0),(X,2.36,z0),(X,2.36,z1)];quad(P if q>0 else P[::-1],LIN);bx(X-.012,X+.012,0,2.0,*sorted((s*.425,s*.45)),PIPE,.003)
        P=[(X,2.0,.44),(X,2.0,-.44),(X,2.36,-.44),(X,2.36,.44)];quad(P if q>0 else P[::-1],LIN)
        pic('car2' if q>0 else 'car1',.24,0,X+q*.002,2.17,0,q*pi/2);pic(['po1','po7'][q>0],.46,.46/PR['po1'][4],X+q*.003,1.45,-.92,q*pi/2,rough=.25);pic('sos',.10,0,X+q*.003,1.35,.62,q*pi/2)
        with at(X,0,.95,q*pi/2):lathe([(0,.02),(.075,.02),(.08,.05),(.08,.38),(.045,.44),(.02,.46),(.02,.50)],RED,0,.10,.10,16);box(.20,.03,.18,PIPE,0,.10,.10,.004)
    bx(-.07,.07,2.0,2.02,-.44,.44,PIPE,0);bx(-.09,.09,-.0,.008,-.44,.44,PIPE,.002);[bx(-.07,.07,0,2.0,*sorted((s*.43,s*.44)),LIN2,0) for s in(-1,)]
    for s in(-1,1):   # cab wall
        X=s*(L-.08)
        with at(X,0,0,-s*pi/2):
            box(2.86,2.40,.04,LIN,0,1.18,-.02,0);box(.74,1.95,.02,M('stel',0xc9ccce,.4,.6),0,.985,.006,.004);box(.80,2.0,.012,BK,0,1.0,.001,.002);box(.42,.62,.012,M('flat',0x14202a,.06),0,1.45,.018,.004);cyl(.012,.012,.10,PIPE,.28,1.0,.04,8,.003,r=(0,0,pi/2))
            for q in(-1,1):box(.62,.74,.014,BK,q*.86,1.46,.002,.004);box(.56,.68,.012,M('flat',0x14202a,.06),q*.86,1.46,.006,.003)
            pic('nt0',.20,0,.52 if 0 else -.86,.92,.005);pic('car1' if s<0 else 'car2',.24,0,0,2.14,.003);pic('pri',.36,0,.86,.95 if 0 else 2.02,.003);pic('pri',.36,0,-.86,2.02,.003)
# light from outside: the platform lamps at night (weak), the day
for s in(-1,1):area((0,3.4,s*3.6),32,.4,480,(1,.96,.9),(0,-.75,-s));area((0,1.7,s*5.2),40,4.0,1700,(1,1,1),(0,-.12,-s),1)
area((0,5.5,0),36,5,1300,(1,1,1),(0,-1,0),1)
for s in(-1,1):area((s*21,1.8,0),6,4,300,(1,1,1),(-s,-.1,0),1);area((s*20,2.4,0),4,2,60,(1,.96,.9),(-s,-.2,0))
STAND=dict(rect=(-15.0,15.0,-.8,.8),obst=[(-.2,.2,-1,1)],extra=[(x,z) for x in np.arange(-17.5,18,2.5).tolist() for z in(-2.4,2.4,-4.8,4.8)]+[(24,0),(-24,0),(20,3.6),(-20,3.6),(20,-3.6),(-20,-3.6)])
PROBE=(-1.4,1.55,0);BOUNDS=(-15.5,0,-1.4,15.5,2.36,1.4);OUT_=None
VIEWS={'a':((-13.8,1.6,.1),(0,1.35,0)),'b':((-9.8,1.5,-.4),(-12.6,1.1,1.3)),'c':((-19.5,1.9,-4.6),(-13,.7,0)),'d':((5.6,1.6,-3.9),(-3,.8,-1.4)),'e':((1.6,1.6,.3),(-.2,1.3,-.2)),'f':((-6.0,1.2,.2),(-5.4,.9,-1.4))}
