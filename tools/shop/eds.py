# Lantern Park: a lane of brick houses, the turnstiles, an old timber stand to the north, a terrace to the south, a pitch between. x along the pitch
from edlib import *
import edlib
from shapely.geometry import Polygon,Point
edlib.gy=lambda x,z:0.;edlib.depth=lambda x,z:0.
_s=open(D+'edt.py').read();g_=lambda x,z:0.;rr=R_;FOOT=[];CP=[M('cobb',c,r) for c,r in((0x565c63,.34),(0x5b5f64,.40))];FLG=M('ashl',0x5f6266,.45);KRB=M('ashl',0x4a4d50,.5)
exec(_s[_s.index("# ================================================================ one house"):_s.index("# ================================================================ rooms one can go into")])
PX,PZ=31.,20.   # half the pitch
BRK=M('bric',0x6a3c30,.8);BRKd=M('bric',0x54342c,.85);CONC=M('conc',0x7c7a74,.8);CONCd=M('conc',0x605f5b,.85);IRG=M('flat',0x1d3a2c,.4,.3);WHT=M('flat',0xe4e2d8,.45);TMB=M('wood',0x5a4632,.6);SEAT=M('wood',0x2c4a3a,.5);AMB=M('flat',0xd8921c,.4)
def flatq(x0,x1,z0,z1,y,m,nx=1,nz=1):surf(lambda u,v:(x0+(x1-x0)*u,y,z1+(z0-z1)*v),nx,nz,m,(x1-x0,z1-z0))
def TER(z):return min(8,max(0,(z-24.2)/.78))*.30   # the terrace as a slope
with grp(0):
    # ---- the grass: mown in bands, worn in the goalmouths
    GR=[M('gras',c,.95) for c in(0x2f4a22,0x3a5729)];n=14
    flatq(-34.4,34.4,-23.6,22.9,-.012,GR[0],14,8)
    for i in range(n):a=-PX+2*PX*i/n;flatq(a,a+2*PX/n,-PZ,PZ,0,GR[i%2],1,6)
    LM_=M('flat',0xe6e8e0,.8)
    def ln_(x0,x1,z0,z1):flatq(x0,x1,z0,z1,.006,LM_)
    w=.055
    for q in(-1,1):
        ln_(-PX,PX,q*PZ-w,q*PZ+w);ln_(q*PX-w,q*PX+w,-PZ,PZ)
        for d,hw in((10.2,11.2),(3.6,5.4)):x=q*(PX-d);ln_(x-w,x+w,-hw,hw);[ln_(min(x,q*PX),max(x,q*PX),r*hw-w,r*hw+w) for r in(-1,1)]
        x=q*(PX-7.2);cyl(.13,.13,.004,LM_,x,.006,0,14,0)
        A=[a for a in np.linspace(-1.2,1.2,25)];P=[(x-q*math.cos(a)*6.0,math.sin(a)*6.0) for a in A if abs(math.cos(a)*6.0)>3.0]
        for (a0,b0_),(a1,b1) in zip(P[:-1],P[1:]):t=np.array([a1-a0,b1-b0_]);t/=np.linalg.norm(t);nn=np.array([-t[1],t[0]])*w;v=[(a0+nn[0],.006,b0_+nn[1]),(a1+nn[0],.006,b1+nn[1]),(a1-nn[0],.006,b1-nn[1]),(a0-nn[0],.006,b0_-nn[1])];quad(v if q>0 else v[::-1],LM_)
        for r in(-1,1):cyl(.02,.02,1.5,WHT,q*PX,.75,r*PZ,8,.004)
    ln_(-w,w,-PZ,PZ);cyl(.13,.13,.004,LM_,0,.006,0,14,0)
    for i in range(48):
        a,b=i/48*2*pi,(i+1)/48*2*pi;v=[(math.cos(t)*R,.006,math.sin(t)*R) for t,R in((a,6-w),(b,6-w),(b,6+w),(a,6+w))];quad(v[::-1],LM_)
    WRN=M('gras',0x5e5636,.95)
    for x,z,a,b in((-28.6,0,2.2,3.0),(28.6,0,2.2,3.0),(0,0,1.8,1.3)):P=[(x,.003,z)]+[(x+math.cos(t)*a*(1+.18*math.sin(3*t+x)),.003,z+math.sin(t)*b*(1+.15*math.cos(4*t))) for t in np.linspace(0,2*pi,21)];add(np.array(P),np.array([(0,i+1,i) for i in range(1,21)]),WRN)
    # goals (their nets hang in the game)
    for q in(-1,1):
        x=q*PX
        for r in(-1,1):cyl(.06,.06,2.44,WHT,x,1.22,r*3.66,12,.004);tube([(x,2.40,r*3.66),(x+q*.9,2.35,r*3.66),(x+q*1.9,.05,r*3.66)],.025,WHT,8,1)
        tube([(x,2.44,-3.70),(x,2.44,3.70)],.06,WHT,12,1);tube([(x+q*1.9,.05,-3.66),(x+q*1.9,.05,3.66)],.025,WHT,8,1)
    # ---- cinder path and the low rail with painted boards
    CIN=M('conc',0x4c4842,.95);flatq(-37.2,37.2,-24.6,-22.9,-.006,CIN,12,1);flatq(-37.2,37.2,22.8,24.3,.0,FLG,14,1);flatq(-37.2,-34.3,-24.6,24.3,-.004,CIN,1,8);flatq(34.3,37.2,-24.6,24.3,-.004,CIN,1,8)
    def fence(P):
        for (x0,z0),(x1,z1) in zip(P[:-1],P[1:]):
            L=math.hypot(x1-x0,z1-z0);n=round(L/2.2);ry=-math.atan2(z1-z0,x1-x0)
            for i in range(n+1):t=i/n;box(.09,1.06,.09,WHT,x0+(x1-x0)*t,.53,z0+(z1-z0)*t,.012)
            with at((x0+x1)/2,0,(z0+z1)/2,ry):tube([(-L/2,1.06,0),(L/2,1.06,0)],.036,WHT,8,1)
    fence([(-34.2,-22.8),(34.2,-22.8)]);fence([(-34.2,22.7),(34.2,22.7)]);fence([(-34.2,-22.8),(-34.2,22.7)]);fence([(34.2,-22.8),(34.2,22.7)])
    AD=['a0','a1','a2','a3','a4','a5','a6','a7']
    def board(n,x,z,ry,w=4.2):
        with at(x,0,z,ry):box(w,.78,.035,TMB,0,.60,0,.006);pic(n,w-.05,.74,0,.60,.0195,rough=.5);pic(n,w-.05,.74,0,.60,-.0195,pi,rough=.5)
    for i in range(14):x=-29.9+i*4.6;(abs(x+.0)>2.9) and board(AD[(i*3+1)%8],x,-22.72,0);board(AD[(i*5)%8],x,22.62,pi) if i not in(3,10) else None
    for i in range(8):z=-17.6+i*5.0;board(AD[(i*3)%8],-34.12,z,pi/2);board(AD[(i*3+4)%8],34.12,z,-pi/2)
    for x in(-15.9,16.2):pic('f_no',.80,0,x,.66,22.755,rough=.5)
    # ---- north: the old stand of timber and iron
    X0,X1=-23.,23.;Zf,Zb=-24.8,-31.6;rows=7
    wall(X0,X1,-.2,1.15,[(-1.3,1.3,0,1.15)],BRK,Zf,1);box(X1-X0,.08,.24,CONC,0,1.17,Zf,.01) if 0 else None
    for q in(-1,1):b0(min(q*1.3,q*X1),max(q*1.3,q*X1),1.12,1.20,Zf-.14,Zf+.10,CONC)
    for i in range(rows):
        y=.62+i*.40;z=Zf-.15-i*.92;b0(X0,X1,-.1,y,z-.92,z,CONCd)
        for q in(-1,1):   # long benches either side of the gangway
            for a,b in((1.5,11.4),(12.5,22.6)):x0,x1=sorted((q*a,q*b));b0(x0,x1,y+.40,y+.45,z-.74,z-.40,SEAT);b0(x0,x1,y+.68,y+.92,z-.80,z-.76,SEAT);[b0(x-.03,x+.03,y,y+.68,z-.78,z-.46,IRG) for x in np.linspace(x0+.3,x1-.3,5)]
    b0(X0,X1,-.1,3.45,Zb-.5,Zb+.10,CONCd);yb=0;wall(X0,X1,-.2,9.4,[],BRK,Zb,1);wall(X0,X1,-.2,9.4,[],BRKd,Zb-.4,-1)
    for x,s in((X0,-1),(X1,1)):wallZ(Zb,Zf,-.2,5.4,x,s,BRK);wallZ(Zb,Zf,-.2,5.4,x-s*.02,-s,BRK);[quad([(x+s*.01,5.4,Zb),(x+s*.01,5.4,Zb+4.6),(x+s*.01,8.6,Zb)] +[(x+s*.01,8.6,Zb)],BRK)]
    for i in range(9):
        x=-21.6+i*5.4;x=x if abs(x)>1 else 0
        if abs(x)<1:continue
        lathe([(.16,1.1),(.16,1.3),(.075,1.4),(.065,6.0),(.11,6.1),(.16,6.3)],IRG,x,0,Zf-.45,10);[tube([(x,5.5,Zf-.45),(x+q*.5,6.05,Zf-.45),(x+q*1.1,6.32,Zf-.45)],.035,IRG,6,3) for q in(-1,1)];tube([(x,5.7,Zf-.45),(x,6.3,Zf+.9)],.03,IRG,6,1)
    CORR=M('stel',0x3c4a44,.55,.5);RF0=(6.35,Zf+1.5);RF1=(9.3,Zb-.6)
    nR=46
    for i in range(nR):   # corrugated: one strip lit, one in shade
        a=X0-.6+(X1-X0+1.2)*i/nR;b=a+(X1-X0+1.2)/nR;m_=(a+b)/2;q0=lambda x,d=0:(x,RF0[0]+d,RF0[1]);q1=lambda x,d=0:(x,RF1[0]+d,RF1[1])
        for u,v,du,dv in((a,m_,0,.05),(m_,b,.05,0)):P=[q0(u,du),q0(v,dv),q1(v,dv),q1(u,du)];quad(P,CORR);quad([(p[0],p[1]-.04,p[2]) for p in P[::-1]],TMB)
    [bx(x-.06,x+.06,6.1,6.3,Zf-.5,Zf+1.4,TMB,.01) for x in np.linspace(X0,X1,10)];b0(X0-.6,X1+.6,5.95,6.42,Zf+1.46,Zf+1.52,M('wood',0xd8cfb8,.5))
    for i in range(60):x=X0-.4+i*.795;tri([(x-.38,5.95,Zf+1.525),(x,5.72,Zf+1.525),(x+.38,5.95,Zf+1.525)],M('wood',0xd8cfb8,.5));tri([(x+.38,5.95,Zf+1.455),(x,5.72,Zf+1.455),(x-.38,5.95,Zf+1.455)],M('wood',0xb8b098,.5))
    # its gable with the clock
    GZ=Zf+1.6;prism([(-5.2,6.35),(5.2,6.35),(0,9.9)],.12,M('wood',0xd8cfb8,.5),0,0,GZ);tube([(-5.5,6.3,GZ+.1),(0,10.05,GZ+.1),(5.5,6.3,GZ+.1)],.10,IRG,8,1);[bx(x-.05,x+.05,6.4,9.8-abs(x)*.68,GZ+.055,GZ+.075,IRG,.004) for x in(-3.6,-2.6,2.6,3.6)];pic('f_nm',5.6,0,0,6.98,GZ+.068);disc('ckT',.72,0,8.35,GZ+.075,.3,(0,.8));lathe([(.72,-.03),(.82,-.02),(.82,.05),(.72,.06)],IRG,0,8.35,GZ+.07,28,(pi/2,0,0));roofq((5.6,6.25,GZ+.2),(5.6,6.25,GZ-5.),(0,10.1,GZ+.2),(0,10.1,GZ-5.),SLT);roofq((-5.6,6.25,GZ-5.),(-5.6,6.25,GZ+.2),(0,10.1,GZ-5.),(0,10.1,GZ+.2),SLT)
    for x in(-21.,-10.5,10.5,21.):tube([(x,6.4,Zf+1.4),(x,9.6,Zf+1.4)],.03,WHT,6,1);z=Zf+1.4;surf(lambda u,v,x=x:(x+u*1.5,8.55+v*.95-.10*u*u,z+.10*math.sin(u*6+x)*u),6,2,M('clot',0xd8921c if abs(x)>20 else 0x16140f,.9),two=1)
    [ (lbody(x,5.35,Zf-.45+.0,1.3),point((x,5.25,Zf-.7),.1,60,(1,.72,.42))) for x in(-18.9,-8.1,8.1,18.9)]
    # benches of the two teams
    for q in(-1,1):
        with at(q*7.2,0,-23.7):b0(-2.3,2.3,0,.40,-.55,-.15,SEAT);b0(-2.4,2.4,0,1.9,-.72,-.66,BRKd);b0(-2.4,2.4,1.88,1.95,-.75,.45,IRG);[wallZ(-.7,.3,0,1.9,s*2.4,-s,BRKd) or wallZ(-.7,.3,0,1.9,s*2.4+s*.02,s,BRKd) for s in(-1,1)]
    # ---- south: the open terrace
    N=8;TW=-24.3
    for i in range(N):
        y=(i+1)*.30;z=24.2+i*.78
        for a,b in((TW,-10.9),(-9.5,9.5),(10.9,30)):b0(a,b,-.1,y,z,z+.80,CONC if i%2 else CONCd);b0(a,b,y-.02,y+.004,z-.01,z+.06,M('flat',0xb8b4a4,.7))
        for g in(-10.2,10.2):[b0(g-.7,g+.7,-.1,y-.30+(k+1)*.15,z+k*.39,z+.80,CONCd) for k in(0,1)]
    for g in(-10.9,-9.5,9.5,10.9):tube([(g,.95,24.2),(g,3.35,30.5)],.026,IRG,8,1);[tube([(g,TER(z)+.0,z),(g,TER(z)+.95,z)],.02,IRG,6,1,False) for z in np.linspace(24.4,30.3,5)]
    YT=2.40;flatq(TW,37.2,30.46,33.4,YT,FLG,14,1);b0(TW,30,-.1,YT-.01,30.46,33.4,CONCd)
    BAR=[(x+(1.8 if r else 0),24.2+j*.78+.30,(j+1)*.30) for r,j in enumerate((2,5)) for x in(-22.0,-18.2,-13.8,-6.6,-2.2,2.2,6.6,13.8,18.2,22.6) if not(x==6.6 and r)]
    for x,z,y in BAR:tube([(x-1.1,y,z),(x-1.1,y+1.08,z),(x+1.1,y+1.08,z),(x+1.1,y,z)],.028,IRG,8,1);tube([(x-1.1,y+.6,z),(x-1.1,y,z+.4)],.02,IRG,6,1);tube([(x+1.1,y+.6,z),(x+1.1,y,z+.4)],.02,IRG,6,1)
    wall(-37.2,37.2,-.3,YT+2.9,[(-27.6,-24.4,-.3,2.72)],BRK,33.4,-1);b0(-37.2,37.2,YT+2.9,YT+3.02,33.2,33.7,CONC)
    with at(8,0,33.38,pi):ivy(-5,1,YT,YT+2.6,420,.03,5);ivy(-24,-19,YT,YT+2.8,420,.03,8)
    for i in range(6):x=-16+i*8.4;pic(AD[(i*3+2)%8],5.0,0,x,YT+1.75,33.38,pi,rough=.6)
    for x in(-21,-12,0,12,21,32):
        with at(x,0,33.38,pi):lantern_w(0,YT+2.05,.42,1.2,60)
    # sides of the terrace: closed by brick, stairs at the west end where one comes in
    for x,s in((30,1),(37.2,-1)):pass
    wallZ(24.2,33.4,-.2,YT+1.1,30.0,1,BRKd);wall(30,37.2,-.2,YT+1.0,[],BRKd,30.42,-1);b0(30,37.2,YT+.98,YT+1.06,30.2,30.6,CONC)
    # the cut one comes in by, and the yard west of it
    for x,sg in((TW,-1),):
        wallZ(24.2,33.4,-.2,YT,x-.02,sg,BRKd);tube([(x+.05,.30+.95,24.4),(x+.05,YT+.95,30.4),(x+.05,YT+.95,33.3)],.028,IRG,8,1);[tube([(x+.05,TER(z),z),(x+.05,TER(z)+.95,z)],.02,IRG,6,1,False) for z in np.linspace(24.6,33.2,7)]
    flatq(-37.2,TW,24.2,34.0,-.002,FLG,6,4)
    b0(-27.75,-27.45,-.1,2.3,26.4,33.4,BRKd);b0(-27.8,-27.4,2.3,2.42,26.3,33.4,CONC);pic('a6',4.0,0,-27.44,1.45,30.2,pi/2);pic('f_no',.8,0,-27.44,1.5,27.2,pi/2)
    with at(-34.6,0,33.0,pi):barrel(-1.2,0,0,1.);barrel(-1.9,0,.1,.95);barrel(-1.5,.84,.05,.85);crate_(.6,0,.1,.6,.36,.44,.1,0xb8842a);crate_(1.3,0,.0,.6,.36,.44,-.1);crate_(1.0,.36,.05,.5,.3,.4,.2,0x9a2a1c)
    pic('a2',4.6,0,-33,1.75,33.38,pi,rough=.6)
    # east and west: walls, more boards, the houses look over
    for q in(-1,1):wallZ(-33,33.4,-.2,3.4,q*37.2,-q,BRK);b0(min(q*37.0,q*37.6),max(q*37.0,q*37.6),3.4,3.52,-33,33.4,CONC);[pic(AD[(i*3+(q>0)*2)%8],4.6,0,q*37.18,1.9,-20+i*8,-q*pi/2,rough=.6) for i in range(6)]
    wall(-37.2,-23,-.2,3.4,[],BRK,-24.7,1);wall(23,37.2,-.2,3.4,[],BRK,-24.7,1);b0(-37.2,-23,3.4,3.52,-25,-24.5,CONC);b0(23,37.2,3.4,3.52,-25,-24.5,CONC)
    # ---- lamps on four iron towers
    for sx in(-1,1):
        for sz in(-1,1):
            x,z=sx*35.6,-27.4 if sz<0 else 36.0;L=[(x+a*.9,0,z+b*.9) for a in(-1,1) for b in(-1,1)];Hh=17.
            for a in(-1,1):
                for b in(-1,1):tube([(x+a*.95,0,z+b*.95),(x+a*.35,Hh,z+b*.35)],.06,IRR,6,1)
            for k in range(7):
                y0,y1=k*Hh/7,(k+1)*Hh/7;r0,r1=.95-.6*y0/Hh,.95-.6*y1/Hh
                for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1)):tube([(x+a*r0,y0,z+b*r0),(x+c*r1,y1,z+d*r1)],.028,IRR,4,1,False);tube([(x+a*r1,y1,z+b*r1),(x+c*r1,y1,z+d*r1)],.028,IRR,4,1,False)
            ry=math.atan2(-x,-z)
            with at(x,Hh+1.1,z,ry,1,.42):
                box(3.6,2.3,.14,IRR,0,0,0,.02)
                for i in range(5):
                    for j in range(3):lathe([(.30,.18),(.24,.06),(.10,.0),(0,0)],M('stel',0xc8ccd0,.25,.9),-1.4+i*.7,-.74+j*.74,.09,12,(pi/2,0,0));cyl(.25,.25,.02,E_(0xf4f2e4,0,10),-1.4+i*.7,-.74+j*.74,.25,12,0,r=(pi/2,0,0))
            d=np.array([-x*.72,-Hh-1,-z*.72]);d/=np.linalg.norm(d);area((x+d[0]*.8,Hh+1.1+d[1]*.8,z+d[2]*.8),3.4,2.2,5200,(1,.95,.86),tuple(d),0,1.75)
    # ---- outside: the lane, the turnstiles
    ZL=37.0;flatq(-66,-21.6,34.6,39.4,0,CP[0],34,4);[flatq(-66,-21.6,a,b,.02,FLG,34,1) for a,b in((34.0,34.75),(39.25,40.0))]
    # turnstile house: stands across the end of the lane, one climbs through it to the back of the terrace
    TX=-27.6
    wall(-41,41,-.2,YT+3.0,[(-27.3,-24.7,0,2.5)],BRK,34.0,1,0) if 0 else None
    S0=dict(mat=('bric',0x6a3c30),wc=0x14120f,tr=0x14120f)
    b0(-30.4,-21.6,2.75,3.35,33.75,34.35,CONC);wall(-30.4,-21.6,-.2,5.4,[(-27.6,-24.4,0,2.72),(-30.0,-28.4,1.0,2.2)],BRK,34.0,1);wall(-30.4,-21.6,5.4,5.4,[],BRK,34,1);[wallZ(33.4,34.0,-.2,5.4,x,s,BRK) for x,s in((-30.4,-1),(-21.6,1))];tri([(-30.4,5.4,34),(-21.6,5.4,34),(-26,8.0,34)],BRK);roofq((-21.3,5.25,34.3),(-21.3,5.25,33.),(-26,8.15,34.3),(-26,8.15,33.),SLT);roofq((-30.7,5.25,33.),(-30.7,5.25,34.3),(-26,8.15,33.),(-26,8.15,34.3),SLT)
    pic('f_nm',4.6,0,-26,4.05,34.03);disc('ckT',.45,-26,6.3,34.03,.3,(0,.8));pic('f_tu',2.2,0,-26,3.05,34.37);[lantern_w(0,0,0) for _ in()]
    with at(-26,0,34.0):lantern_w(-2.15,2.75,.42,1.25,55);lantern_w(2.15,2.75,.42,1.25,55)
    # the passage climbs inside: a ramp of steps from the lane up to the terrace's back
    for i in range(1):pass
    return_=None
    # ticket window
    with at(-29.2,0,34.0):b0(-.8,.8,1.0,2.2,-.5,-.45,TMB);glassp(0,1.6,1.5,1.1,-.12,.9,k=1);[b0(-.8+k*.4-.012,-.8+k*.4+.012,1.0,2.2,-.12,-.09,BSS) for k in range(5)];box(1.8,.07,.40,TMB,0,.98,.05,.01);pic('f_tk',1.5,0,0,2.48,.03);area((0,1.6,.12),1.3,.9,10,(1,.66,.34),(0,-.3,1))
    pic('f_ad',.95,0,-22.8,1.75,34.03);pic('po0',.62,0,-23.6-.0,1.7,34.03) if 0 else None;pic('po0',.62,0,-22.0-.0,1.7,34.03)
    # three turnstiles
    for x in(-27.0,-26.,-25.):
        b0(x-.62 if x==-27. else x-.40,x-.34,0,1.15,33.5,34.5,IRG)
        lathe([(.10,0),(.10,.9),(.13,.95),(.13,1.02),(0,1.04)],IRG,x+.42,0,34.0,12);[tube([(x+.42,.85,34.0),(x+.42-math.cos(a)*.62,.85,34.0+math.sin(a)*.62)],.02,BSS,8,1) for a in(0,2.09,4.19)]
    b0(-24.72,-24.4,0,1.15,33.5,34.5,IRG)
    # stall
    with at(-33.2,0,35.0):
        w1=M('wood',0x5a1a14,.45);b0(-1.5,1.5,0,1.0,-.75,.0,w1);box(3.2,.05,.95,TMB,0,1.02,-.36,.01);[b0(q*1.46-.04,q*1.46+.04,1.0,2.45,z-.04,z+.04,w1) for q in(-1,1) for z in(-.7,.0)];wall(-1.5,1.5,1.0,2.5,[],TMB,-.74,1)
        for i in range(10):a=-1.6+i*.32;quad([(a,2.2,.65),(a+.32,2.2,.65),(a+.32,2.62,-.8),(a,2.62,-.8)],M('clot',0xe8dcc0 if i%2 else 0xa8281c,.9));quad([(a+.32,2.2,.65),(a,2.2,.65),(a,2.62,-.8),(a+.32,2.62,-.8)],M('clot',0xe8dcc0 if i%2 else 0xa8281c,.9));quad([(a,2.02,.66),(a+.32,2.02,.66),(a+.32,2.2,.65),(a,2.2,.65)],M('clot',0xe8dcc0 if i%2 else 0xa8281c,.9))
        pic('f_pi',2.3,0,0,.55,.006);box(.95,.36,.42,M('stel',0xb0b4b6,.3,.9),-.75,1.23,-.35,.01);quad([(-1.2,1.08,-.13),(-.3,1.08,-.13),(-.3,1.38,-.13),(-1.2,1.38,-.13)],GLS)
        for i in range(8):lathe([(0,0),(.055,0),(.075,.045),(.07,.06),(0,.075)],M('flat',0xb8803c,.5),-1.08+(i%4)*.21,1.415,-.45+(i//4)*.18,10)
        lathe([(0,0),(.15,0),(.17,.1),(.17,.34),(.12,.42),(.03,.46),(0,.47)],COP,.35,1.045,-.4,16);[lathe([(.02,0),(.036,.0),(.04,.10),(.036,.10),(0,.01)],CER,.72+(i%3)*.12,1.045,-.5+(i//3)*.14,10) for i in range(6)]
        for i in range(4):[box(.09,.34,.02,M('clot',0xd8921c if k%2 else 0x16140f,.95),1.30-.0,2.02-i*0-.17*0-k*.10,-.55+i*.17,0) for k in range(0)]
        tube([(1.0,2.1,.0),(1.45,2.1,.0)],.01,IRO,5,1);[pic('f_sc',.13,.62,1.06+i*.14,1.78,.01,0,0,0,rough=.95) for i in range(3)]
        lbody(0,1.98,.1,1.1);point((0,1.95,.1),.06,42,(1,.66,.34))
    # the brick houses along the lane, chimneys and all
    HB=[('bric',0x6a3c30),('bric',0x5c382e),('bric',0x704434),('bric',0x54342c)]
    for i in range(6):bld(-63.6+i*5.2,40.0,pi,5.1,6,dict(mat=HB[i%4],fl=2,roof='s',pt=.9,h0=2.8,ori=0,ivy=.6 if i%3==1 else 0,lan=0,nw=2,wc=WDC[(i*3)%8],q=0,st=TRM))
    for i in range(6):x=-63.6+i*5.2;x<-38 and bld(x,34.0,0,5.1,6,dict(mat=HB[(i+2)%4],fl=2,roof='s',pt=.9,h0=2.8,ori=0,ivy=.6 if i==3 else 0,lan=0,nw=2,wc=WDC[(i*3+4)%8],q=0,st=TRM))
    wall(-37.6,-30.4,-.2,3.6,[],BRK,34.0,1);b0(-37.6,-30.4,3.6,3.72,33.6,34.2,CONC);pic('a0',4.4,0,-35.4,2.3,34.02) ;wall(-32.6,-21,-.2,3.2,[],BRK,40.0,-1);b0(-32.6,-21,3.2,3.32,39.8,40.3,CONC);wallZ(34,40,-.2,3.2,-21.6,-1,BRK);b0(-21.8,-21.4,3.2,3.32,34,40,CONC);pic('a5',4.6,0,-26.6,1.8,39.98,pi);pic('a3',4.6,0,-21.62,1.8,37,-pi/2)
    for x,z in((-60,34.45),(-51,39.6),(-42.5,34.45),(-36.9,39.6),(-23,39.6)):lamppost(x,z,0,95)
    # west end of the lane: the arch one came through
    with at(-66,0,37,pi/2):am=M('ashl',0x57575a,.85);wall(-3.2,3.2,-.2,5.2,[(-1.2,1.2,-.2,2.95)],am);arch_fill(0,-.2,2.4,3.15,am,1.0,TRM);reveal(-1.2,1.2,-.2,.8,1.0,TRM,0);b0(-1.25,1.25,-.2,3.05,-1.1,-1.0,DARK);box(6.5,.18,.7,TRMd,0,5.25,-.2,.03);lantern_w(-1.75,2.3,.4,1.2,50);lantern_w(1.75,2.3,.4,1.2,50);pic('p_rb',1.2,0,0,3.9,.03)
    # roofs around the ground
    PL=[]
    for i in range(12):x=-34+i*6.3;PL.append((x,-39.5-(i%2)*1.2,0))
    for i in range(9):z=-28+i*7;PL.append((43.8+(i%2),z,-pi/2))
    for i in range(7):z=-28+i*7.6;PL.append((-43.8-(i%2),z,pi/2)) if z<22 else None
    for i in range(9):PL.append((-14+i*6.6,41.5+(i%2),pi))
    for x,z,ry in PL:
        w,d,h=rr.uniform(5.4,6.2),7,rr.uniform(5.2,7.4);m=M(*HB[rr.randrange(4)],.85)
        with at(x,0,z,ry):
            wall(-w/2,w/2,0,h,[],m,0,1);[wallZ(-d,0,0,h,q*w/2,q,m) for q in(-1,1)];hr=2.6;roofq((-w/2-.1,h-.1,.25),(w/2+.1,h-.1,.25),(-w/2-.1,h+hr,-d/2),(w/2+.1,h+hr,-d/2),SLT,.04,3,1)
            for q in(-1,1):t=TS[m['tex']];P=[(q*w/2,h,0),(q*w/2,h,-d),(q*w/2,h+hr,-d/2)];tri(P if q>0 else P[::-1],m)
            chimney(rr.choice([-1,1])*w*.38,h+hr*.5,h+hr+1.0,-d/2,.6,1.0,m,3,rr.random()<.5)
            for q in(-.27,.27):
                for y in(h-1.3,h-3.9):box(1.05,1.5,.05,TRM,q*w,y,.0,0);glassp(q*w,y,.85,1.3,.03,litw());b0(q*w-.43,q*w+.43,y-.02,y+.02,.03,.05,TRM)
# light of the sky
area((-10,30,3),120,90,2600,(.42,.55,.92),(0,-1,0),0)
area((-8,34,3),130,100,70000,(.80,.90,1.0),(0,-1,0),1);area((-40,34,40),50,40,24000,(1,.90,.76),(.55,-.62,-.55),1,.7)
# ---- where one can go: [x0 x1 z0 z1 y0 y1] boxes with a height that may run along z; 'P' = the grass, only over the rail
WK=[[-65.2,-22.0,34.4,39.6,0,0,'z'],[-27.1,-24.6,23.5,34.8,0,0,'z'],[-24.1,37.0,30.44,33.2,YT,YT,'z'],[-24.1,30,24.2,30.44,0,YT,'z'],[-37.0,37.0,22.95,24.25,0,0,'z'],[-37,-27.9,24.0,33.1,0,0,'z'],[-37,-34.4,-24.4,24.3,0,0,'z'],[34.4,37,-24.4,24.3,0,0,'z'],[-37,37,-24.4,-23.0,0,0,'z'],[-1.2,1.2,-31.2,-24.4,.6,3.4,'-z']]
OB=[(a,b,c,d) for a,b,c,d in((-34.8,-31.6,34.0,35.2),(-28.3,-27.45,26.3,34.6),(-24.4,-24.05,24.3,33.4),(-37.2,-32.4,32.2,33.4),(-24.55,-24.3,33.4,34.6),(-9.7,-4.7,-24.5,-23.35),(4.7,9.7,-24.5,-23.35))]+[(x-1.15,x+1.15,z-.05,z+.05) for x,z,y in BAR]+[(x-.2,x+.2,z-.2,z+.2) for x,z in((-60,34.45),(-51,39.6),(-42.5,34.45),(-36.9,39.6),(-23,39.6))]
_p=[]
def ywk(q,x,z):
    t=(z-q[2])/(q[3]-q[2]);t=t if q[6]=='z' else 1-t;return q[4]+(q[5]-q[4])*t
for q in WK:
    nx=max(1,round((q[1]-q[0])/2.6));nz=max(1,round((q[3]-q[2])/2.0))
    for i in range(nx+1):
        for j in range(nz+1):x=q[0]+(q[1]-q[0])*i/nx;z=q[2]+(q[3]-q[2])*j/nz;_p.append((x,ywk(q,x,z),z))
for x in range(-30,31,6):
    for z in range(-19,20,6):_p.append((x,0,z))
STAND=dict(rect=(-66,38,-32,40),obst=OB,extra=[],pts=_p);PROBE=(0,7,6);BOUNDS=(-66,-1,-34,46,24,42)
OUT_=dict(lan=[[round(v,2) for v in q] for q in LAN],smk=[[round(v,2) for v in q] for q in SMK])
json.dump(dict(wk=WK,obs=OB,bar=[[round(v,2) for v in q] for q in BAR],lan=OUT_['lan'],smk=OUT_['smk']),open(D+'eds.json','w'))
VIEWS=dict(a=((-64,1.62,37),(-30,2.2,36.6)),b=((-33,1.62,38.4),(-26,2.2,33)),c=((-14,YT+1.62,31.5),(8,.5,-10)),d=((2,1.62,24),(-8,3,-24)),e=((-12,1.6,6),(12,4,32)),f=((20,1.62,-10),(-20,3,10)))
