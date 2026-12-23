from base import *
import base;base.TILT=1
X0,X1,Z0,Z1,H=-10,10,-7,7,3.6
FL=M('vinl',0xcfcabd,.12);WAL=M('flat',0xe6e2d8,.6);ORN=M('flat',0xd8580e,.35);WDK=M('wood',0x7a5636,.5);WLT=M('hino',0xc39c6a,.45);GRNt=M('flat',0x2c4a30,.6)
with grp(0):
    flat(X0,X1,Z0,Z1,0,1,FL);ceilgrid(X0,X1,Z0,Z1,H,.9)
    wallX(X0,X1,0,H,Z0,1,WAL);wallZ(Z0,Z1,0,H,X0,1,WAL);wallZ(Z0,Z1,0,H,X1,-1,WAL)
    # painted frieze: deep band with the department names over each counter
    CRM=M('flat',0xf6f1e2,.5);GRB=M('flat',0x1f7a38,.4)
    bx(X0,X1,2.62,3.42,Z0,Z0+.10,CRM,.004);bx(X0,X0+.10,2.62,3.42,Z0,4.2,CRM,.004);bx(X1-.10,X1,2.62,3.42,Z0,5.2,CRM,.004)
    bx(X0,X1,3.42,3.50,Z0,Z0+.115,GRB,.003);bx(X0,X0+.115,3.42,3.50,Z0,4.2,GRB,.003);bx(X1-.115,X1,3.42,3.50,Z0,5.2,GRB,.003)
    def dept(n,w,x,z,ry):
        with at(x,3.02,z,ry):box(w+.10,w*.229+.10,.07,GRB,0,0,.03,.006);pic(n,w,0,0,0,.067,e=(0,.55))
    dept('k_dairy',2.9,-6.0,Z0+.10,0);dept('k_meat',2.9,.4,Z0+.10,0);dept('k_fish',2.9,6.6,Z0+.10,0);dept('k_drink',2.9,X0+.10,-2.0,pi/2);dept('k_veg',2.9,X1-.10,1.55,-pi/2);dept('k_deli',2.6,X1-.10,-3.9,-pi/2)
    frontglass(X0,X1,Z1,H,[(6.3,8.3)],trans=2.5,mull=1.9);bx(X0,X1,3.0,H,Z1-.12,Z1-.06,ORN,.004);pic('mylogo',3.4,0,-1.5,3.3,Z1-.123,pi);pic('mylogo',2.2,0,7.3,3.3,Z1-.123,pi)
    bx(6.0,8.6,0,.011,5.3,6.9,RUB,.004)
    for x in(-8.4,-5.9,-3.3,-.7,1.9,4.4,7.0):led(x-.06,x+.06,-6.0,6.2,H,120)
    for x,z in((-4.6,-1.4),(-.6,3.4),(3.2,-2.0),(6.4,3.6),(-8,4)):aircon(x,z,H)
    for x,z in((-7,3.6),(-1,-5),(4.6,1.5),(8.6,-2)):dome(x,H,z)
    for x in(-7.2,-2,3.2,8.2):
        for z in(-4.5,0,4.5):sprk(x,H,z)
# ================================================================ open chilled wall cases
def hcard(n,x,y,z,rx=-.12,w=.22,ry=0):
    pic(n,w,0,x,y,z,ry,rx,rough=.4)
def awning(W,c0,c1,y0=2.60,y1=2.37,z0=.10,z1=.74):
    n=max(6,round(W/.24));w=W/n;a=math.atan2(y0-y1,z1-z0);L=math.hypot(y0-y1,z1-z0)
    for i in range(n):
        x=-W/2+(i+.5)*w;m=c0 if i%2 else c1;box(w-.001,.012,L,m,x,(y0+y1)/2,(z0+z1)/2,.001,r=(a,0,0));prism([(-w/2+.0005,0),(-w/2+.0005,-.075),(-w*.3,-.098),(0,-.106),(w*.3,-.098),(w/2-.0005,-.075),(w/2-.0005,0)],.006,m,x,y1,z1)
def deckcase(W,sign,rows,deep=.95,ht=2.1,k0=0,m=WPL,e=30,mir=1,cards=(),aw=None):
    """local: back at z=0, goods face +z, x centred"""
    box(W,.34,deep,m,0,.17,deep/2,.008);box(W,.10,.02,DG,0,.05,deep+.002,.002);box(W,ht-.3,.05,M('flat',0xe2e6e8,.4),0,(ht+.3)/2,.03,.001);box(W,.26,deep-.32,m,0,ht+.13,(deep-.32)/2,.01);box(W,.05,.012,ORN,0,ht+.02,deep-.312,.001)
    box(W-.1,.03,.05,LED,0,ht-.012,deep-.42,.002)
    p=lib_world((0,ht-.03,deep-.42));d=lib_dir((0,-1,-.35));area(p,*((W-.1,.05) if abs(d[2])>abs(d[0]) else (W-.1,.05)),e*W/3,(1,.985,.96),d)
    for s in(-1,1):box(.035,ht+.26,deep-.3,m,s*W/2,(ht+.26)/2,(deep-.3)/2,.004);box(.035,.5,.3,m,s*W/2,.25,deep-.15,.004)
    for i,(y,d_,k) in enumerate(rows):
        box(W-.05,.016,d_,WPL,0,y-.008,.05+d_/2,.001);box(W-.05,.04,.01,LG,0,y-.014,.055+d_,.001);rail(-W/2+.04,W/2-.04,y-.014,.0615+d_)
        K=k if isinstance(k,tuple) else(k,);w=(W-.08)/max(1,len(K))
        for j,kk in enumerate(K):
            if kk:fill(kk,-W/2+.04+j*w,-W/2+.04+(j+1)*w,y,.05+d_-.01,2 if i else 3,k0+i*2+j*3)
    if aw:awning(W-.02,*aw)
    for q,(nm,lv) in enumerate(cards):   # hand-written cards hang from the shelf edges, one every so often
        y,d_=rows[lv][:2] if rows and lv<len(rows) else (.42,.80);x=-W/2+W*(q+.5)/len(cards)+.07*math.sin(q*5);hcard(nm,x,y-.075-(.02 if lv==0 else 0),.05+d_+.022+.008*(q%2),.10,.23)
import lib
def lib_world(p):return tuple(float(v) for v in (lib.ST[-1]@np.array([*p,1.]))[:3])
def lib_dir(d):
    a=np.array(lib_world((0,0,0)));b=np.array(lib_world(d));return tuple(b-a)
def tagp(n,x,y,z,ry=0,rx=-.25,w=.25):   # price card on a stick
    pic(n,w,0,x,y,z,ry,rx);pic(n,w,0,x-.002*math.sin(ry),y,z-.002*math.cos(ry),ry+pi,-rx);
with grp(0):
    # back wall, left to right: dairy & eggs, meat, fish
    with at(-6.0,0,Z0+.12,0):deckcase(6.6,None,[(.42,.80,('ctn','ctn','swt','ctn')),(.80,.56,('ctn','swt','dly2' if 0 else 'ctn')),(1.15,.50,('swt','ctn','swt')),(1.47,.44,('ctn','swt')),(1.78,.38,('swt','ctn','swt'))],cards=[('h29',0),('h28',2),('h29',3),('h26',0),('h27',2),('h28',0),('h27',3),('h26',2)],aw=(M('flat',0xf6f3ea,.7),M('flat',0x3a7cc0,.7)))
    with at(.4,0,Z0+.12,0):deckcase(5.8,None,[(.42,.80,('meat','meat')),(.80,.56,('meat',)),(1.15,.50,('meat',)),(1.47,.44,('soz','meat')),(1.78,.38,('meat','ctn'))],m=WPL,k0=1,cards=[('h16',0),('h17',2),('h18',0),('h19',3),('h16',2),('h18',3),('h17',0)],aw=(M('flat',0xf6f3ea,.7),M('flat',0xc22a22,.7)))
    with at(6.6,0,Z0+.12,0):
        deckcase(6.0,None,[(.42,.80,()),(.80,.56,('fish',)),(1.15,.50,('fish',)),(1.47,.44,('fish','fish')),(1.78,.38,('fish','tin'))],k0=2,cards=[('h22',0),('h20',2),('h21',0),('h20',3),('h22',0),('h21',2),('h20',0)],aw=(M('flat',0xf6f3ea,.7),M('flat',0x1d5a9c,.7)))
        # whole fish on crushed ice in white boxes
        rf=random.Random(3);ICE=M('flat',0xe9f3f6,.35);FOM=M('flat',0xf4f5f3,.7);FC=[(0x8fa6b4,0x31424e),(0xc9544a,0x8e2a28),(0x9fb4be,0x2c4a5c),(0xb8c4c8,0x55636c)]
        for b in range(8):
            with at(-2.62+b*.75,.43,.45,0,1,.10):
                box(.70,.13,.02,FOM,0,.065,.34,.004);box(.70,.13,.02,FOM,0,.065,-.34,.004);[box(.02,.13,.70,FOM,q*.34,.065,0,.004) for q in(-1,1)]
                surf(lambda u,v:((u-.5)*.66,.085+.012*math.sin(u*31+b)*math.sin(v*27)+.010*math.sin(u*53+v*41),(.5-v)*.66),9,9,ICE,ang=20)
                c0,c1=(M('flat',c,.18) for c in FC[b%4])
                for i in range(4):
                    z=-.23+i*.15;y=.118;L=rf.uniform(.46,.54);a=rf.uniform(-.07,.07)
                    with at(rf.uniform(-.02,.02),y,z,a+(pi if b%2 else 0)):
                        lathe([(0,-L/2),(.012,-L*.47),(.030,-L*.36),(.040,-L*.18),(.038,.02),(.026,L*.22),(.012,L*.36),(.009,L*.40)],c0,0,0,0,9,(0,0,pi/2),sc=(1,.62) if 0 else (1,1),ang=80)
                        prism([(-L*.02,.030),(-L*.30,.026),(-L*.30,.036),(-L*.02,.041)],.018,c1,0,0,0);prism([(L*.38,0),(L*.50,.050),(L*.47,0),(L*.50,-.045)],.006,c1,0,.0,0);cyl(.0065,.0065,.004,WPL,L*0-.0+(-L*.41),.012,.022,8,0,(pi/2,0,0));cyl(.0035,.0035,.005,BLK,-L*.41,.012,.0225,6,0,(pi/2,0,0))

    # left wall: drinks & beer
    with at(X0+.12,0,-2.0,pi/2):deckcase(7.0,None,[(.42,.80,('pet','pet','canb','canb')),(.80,.56,('pet','pet','can','can')),(1.15,.50,('pet','pet','can','can')),(1.47,.44,('pet','pet','can','can')),(1.78,.38,('pet','pet','can','can'))],cards=[])
    # right wall, back: deli; front: chilled vegetables
    with at(X1-.12,0,-3.9,-pi/2):deckcase(3.8,None,[(.42,.80,()),(.80,.56,('soz',)),(1.15,.50,('ben','bowl')),(1.47,.44,('soz','snd')),(1.78,.38,('snd','oni'))],m=M('hino',0xb98a58,.5),cards=[('h24',2),('h23',0),('h25',2),('h24',0),('h23',3),('h25',0)]);DELI_=1
BLP_=M('flat',0x2460b8,.35);FOW_=M('flat',0xf2f3f0,.7)
# ================================================================ fruit and vegetables
def ball(r,m,x,y,z,sq=1,ry=0,seg=8,stem=None):
    lathe([(0,-r*sq),(r*.62,-r*.72*sq),(r,-r*.05),(r*.86,r*.52*sq),(r*.45,r*.88*sq),(0,r*.80*sq)],m,x,y,z,seg,(rnd.uniform(-.4,.4),ry,rnd.uniform(-.4,.4)),ang=70)
    if stem:cyl(.004,.003,.02,stem,x,y+r*sq*.88,z,4,0)
def F(c,r=.35):m=dict(M('flat',c,r));m['pr']=1;return m   # produce: shaded from its shape (export.py)
APP=[F(0xa81c18,.22),F(0xb8301c,.22),F(0xc0482a,.22)];ORA=[F(0xe07a10,.5),F(0xe88a18,.5)];LEM=F(0xe8c820,.45);TOM=[F(0xc42414,.14),F(0xd03418,.14)];ONI=[F(0xb87434,.35),F(0xa8642a,.35)];POT=F(0xb08a54,.8);CAB=[F(0x9cc06a,.5),F(0x86b050,.5)];LET=[F(0x7cb03c,.5),F(0x94c04c,.5)]
CAR=F(0xe0661a,.5);DAI=F(0xe8e8dc,.4);CUC=[F(0x2c5a22,.4),F(0x244e1e,.4)];EGG=F(0x241030,.1);BAN=[F(0xe8c42c,.45),F(0xe0ba30,.45)];AVO=F(0x26321a,.6);STE=F(0x4a3a20,.8);PAP=[F(0xc82014,.12),F(0xe8b010,.12),F(0x2c7a24,.14)];GRAPE=F(0x2a1838,.2);SPI=[F(0x2e6a24,.5),F(0x3a7a2a,.5)]
def heap(w,d,r,fn,lay=3,y=0):   # a pile in a shallow tray, w along x, d along z
    for l in range(lay):
        a,b=w-2*r*(.9*l),d-2*r*(.9*l);nx,nz=max(1,int(a/(2*r*1.02))),max(1,int(b/(2*r*1.02)))
        for i in range(nx):
            for j in range(nz):fn((i+.5)/nx*a-a/2+rnd.uniform(-.1,.1)*r,y+r*.95+l*r*1.45,(j+.5)/nz*b-b/2+rnd.uniform(-.1,.1)*r,i,j,l)
def rod(m,L,r0,r1,x,y,z,ry,tip=None,bend=0,seg=7):
    c,s=math.cos(ry),math.sin(ry);P=[(x+c*t*L-0*s,y+bend*(1-(2*t)**2),z-s*t*L) for t in(-.5,-.42,-.15,.2,.44,.5)];tube(P,[r0*.4,r0*.9,r0,(r0+r1)/2,r1,r1*.4],m,seg,1,True)
def leafy(x,y,z,s,mm,seed,ry=0):
    rr=random.Random(seed)
    for i in range(5):
        a=ry+rr.uniform(-.5,.5);L=s*rr.uniform(.8,1.1);ox=rr.uniform(-.06,.06)*s*3
        def f(u,v,a=a,L=L,ox=ox,i=i):
            w=.32*s*math.sin(pi*min(1,.12+v*.9))*(u-.5)*2;return(x+math.cos(a)*(ox+w)+math.sin(a)*L*(v-.5),y+.02+i*.011*s*3+.05*s*math.sin(u*9+i)*v,z-math.sin(a)*(ox+w)+math.cos(a)*L*(v-.5))
        surf(f,2,4,mm[i%2],two=1)
    tube([(x-math.sin(ry)*s*.5,y+.03,z-math.cos(ry)*s*.5),(x-math.sin(ry)*s*.15,y+.04,z-math.cos(ry)*s*.15)],.018*s*3,F(0xd8e0b8,.5),6,1)
def banana(x,y,z,ry,s=1):
    with at(x,y,z,ry,s):
        for i in range(5):
            a=(i-2)*.20;m=BAN[i%2];P=[(math.sin(a)*t*.10+(i-2)*.012,.105-.135*(t-.35)**2*4-.02*abs(i-2),-.09+t*.18) for t in(0,.12,.35,.65,.9,1)];tube(P,[.007,.012,.0175,.0175,.011,.005],m,6,1)
        cyl(.014,.012,.03,F(0x8a8430,.6),0,.075,-.10,6,0)
def item(k):
    def f(x,y,z,i,j,l):
        r_=rnd.random()
        if k=='app':ball(.042,APP[(i+j)%3],x,y,z,.92,r_*6,8,STE)
        elif k=='ora':ball(.036,ORA[(i+l)%2],x,y,z,.86,r_*6,7)
        elif k=='lem':ball(.032,LEM,x,y,z,1.2,r_*6,7)
        elif k=='tom':ball(.038,TOM[(i+j)%2],x,y,z,.84,r_*6,8,SPI[0])
        elif k=='oni':ball(.043,ONI[(i+j)%2],x,y,z,.9,r_*6,8)
        elif k=='pot':blob(.042,POT,x,y,z,(1.25,.8,.95),int(r_*99),.25,6,4,r_*6)
        elif k=='cab':ball(.093,CAB[(i+j)%2],x,y,z,.82,r_*6,10)
        elif k=='let':ball(.080,LET[(i+j)%2],x,y,z,.84,r_*6,9)
        elif k=='avo':ball(.036,AVO,x,y,z,1.25,r_*6,7)
        elif k=='pap':ball(.042,PAP[(i//2)%3],x,y,z,1.05,r_*6,6,SPI[1])
    return f
RAD=dict(app=.042,ora=.036,lem=.032,tom=.038,oni=.043,pot=.044,cab=.09,let=.078,avo=.036,pap=.042)
def bin_(k,w,d,x,z,tag,lay=2,y=0,cr=WLT):
    """one shallow wooden crate of produce in local coordinates of a sloping table"""
    t=.012;box(w,.01,d,cr,x,y+.005,z,.001);[box(w,.075,t,cr,x,y+.0375,z+s*(d/2-t/2),.002) for s in(-1,1)];[box(t,.075,d,cr,x+s*(w/2-t/2),y+.0375,z,.002) for s in(-1,1)]
    with at(x,y+.012,z):
        a,b=w-.04,d-.04
        if k in RAD:heap(a,b,RAD[k],item(k),lay)
        elif k=='ban':[banana(-a/2+.11+i*.17,.0+j*.02,-b/2+.13+j*.17,rnd.uniform(-.2,.2),1.05) for i in range(int(a/.17)) for j in range(int(b/.17))]
        elif k=='car':[rod(CAR,.17,.017,.007,rnd.uniform(-.01,.01)+(-a/2+.1+(i%2)*.18 if a>.34 else 0),.02+l*.028,-b/2+.02+j*.036,rnd.uniform(-.08,.08)+(pi if j%2 else 0)) for l in range(3) for j in range(int(b/.036)) for i in range(2 if a>.34 else 1)]
        elif k=='cuc':[rod(CUC[j%2],.21,.0135,.012,(-a/2+.115+i*.22 if a>.42 else 0),.018+l*.024,-b/2+.02+j*.028,rnd.uniform(-.06,.06),bend=.006) for l in range(3) for j in range(int(b/.028)) for i in range(2 if a>.42 else 1)]
        elif k=='egg':[rod(EGG,.13,.026,.016,-a/2+.08+i*.15,.028+l*.045,-b/2+.035+j*.056,rnd.uniform(-.1,.1)) for l in range(2) for j in range(int(b/.056)) for i in range(int(a/.15))]
        elif k=='dai':[(rod(DAI,.36,.038,.024,0,.04+l*.07,-b/2+.045+j*.08,rnd.uniform(-.03,.03)),leafy(.21,.03+l*.07,-b/2+.045+j*.08,.10,SPI,j,pi/2)) for l in range(2) for j in range(int(b/.08))]
        elif k=='spi':[leafy(-a/2+.07+i*.13,l*.05,-b/2+.15+j*.28,.27,SPI,i*7+j+l*31) for l in range(2) for i in range(int(a/.13)) for j in range(max(1,int(b/.28)))]
    if tag:(tagp(tag,x,y+.225,z-d/2+.05,0,-.22,min(.27,w-.05)),box(.012,.13,.004,ALU,x,y+.10,z-d/2+.042,0))
def island(cx,cz,L,layout,w=1.25,ry=0):
    """two sloping sides, L along local x; layout = [[(kind,tag)...] front side, back side]"""
    with at(cx,0,cz,ry):
        TW=M('flat',0xf0f0ea,.4);TRF=M('flat',0x2f6e38,.95);box(L-.08,.5,w-.16,TW,0,.27,0,.006);box(L-.075,.09,w-.155,GRB,0,.40,0,.003);box(L,.05,w,TW,0,.54,0,.006);box(L-.02,.03,w-.02,BLK,0,.015,0);BLP=M('flat',0x2460b8,.35);YLP=M('flat',0xe0b020,.4);FOW=M('flat',0xf2f3f0,.7);DAN=M('flat',0xb8905c,.85)
        for s in(0,1):
            with at(0,0,0,s*pi):
                n=len(layout[s]);bw=L/n
                with at(0,.60,w/4+.015,0,1,.28):
                    box(L-.02,.02,w/2,TRF,0,-.012,0,.002);[box(.02,.22,w/2,TW,q*(L/2-.02),-.10,0,.002) for q in(-1,1)]
                    for i,(k,t) in enumerate(layout[s]):bin_(k,bw-.03,w/2-.05,-L/2+bw*(i+.5),0,t,3 if k in('app','ora','tom','lem') else 2,0,(BLP,FOW,DAN,YLP)[(i+s*2+int(cz<0))%4])
        for q in(-1,1):   # the cartons they came in, at both ends
            with at(q*(L/2+.17),0,0,q*pi/2):
                for a in range(3):
                    for l in range(2 if a!=1 else 3):n=f'dan{(a+l+int(cz<0)*2+(q>0))%4}';box(.36,.21,.26,DAN,-.40+a*.40,.105+l*.212,-.02,.003);pic(n,.35,.205,-.40+a*.40,.105+l*.212,.1125)
with grp(0):
    island(6.0,1.9,2.6,[[('app','h0'),('ora','h1'),('ban','h2'),('lem','h3')],[('tom','h4'),('avo','h5'),('pap','h6'),('app','h0')]],ry=pi/2)
    island(6.0,-1.6,2.6,[[('cab','h7'),('car','h9'),('oni','h10'),('pot','h11')],[('let','h8'),('egg','h12'),('cuc','h13'),('dai','h14')]],ry=pi/2)
    for z in(1.9,-1.6):[pic('k_veg',2.0,0,6.0+q*.02,2.75,z,q*pi/2,e=(0,.4)) for q in(-1,1)];box(.034,.50,2.04,GRB,6.0,2.75,z,.003);[tube([(6.0,3.0,z+q*.9),(6.0,H,z+q*.9)],.003,ALU,4,1) for q in(-1,1)]
    # chilled wet case along the right wall: leaves, mushrooms, cut fruit
    with at(X1-.12,0,1.55,-pi/2):
        W=6.2;deckcase(W,None,[(1.47,.44,('ctn','dly','ctn','swt')),(1.78,.38,('sau','sau'))],m=WPL,e=26,aw=(M('flat',0xf6f3ea,.7),M('flat',0x2a8a40,.7)))
        for r,(y,d_) in enumerate(((.42,.80),(.95,.52))):
            box(W-.05,.02,d_,BLK,0,y-.01,.05+d_/2,.001);ks=[['spi','cab','let','spi','pap','tom','spi'],['spi','cuc','spi','car','spi','egg']][r];bw=(W-.1)/len(ks)
            with at(0,y+.02,.05+d_/2,0,1,.12):
                for i,k in enumerate(ks):bin_(k,bw-.02,d_-.04,-W/2+.05+bw*(i+.5),0,dict(cab='h7',let='h8',tom='h4',cuc='h13',car='h9',egg='h12',pap='h6',spi='h15').get(k,'h15'),2,0,(BLP_,FOW_)[i%2])
    pic('flyer',.62,0,X1-.013,1.75,5.35,-pi/2)
with grp(0):
    with at(X1-.12,0,-3.9,-pi/2):   # piles of fried food on steel trays with tongs; the shop curtain and two lanterns above
        KO=[F(0xa8642a,.8),F(0xb87434,.8),F(0x945220,.8)];EB=F(0xd8a048,.75)
        for i,k in enumerate(('kor','kar','ebi','kor','kar')):
            with at(-1.48+i*.74,.43,.44,0,1,.10):
                loft([(.62,.62,.03,.0),(.68,.68,.04,.035),(.70,.70,.04,.036),(.665,.665,.04,.034),(.60,.60,.03,.006)],SS,0,0,0,2,cap=(1,1));box(.60,.003,.60,WPL,0,.0085,0,0)
                if k=='kor':heap(.56,.56,.052,lambda x,y,z,i,j,l:blob(.056,KO[(i+j)%3],x,y*.62+.004,z,(1.25,.52,.86),i*7+j+l,.12,8,5,rnd.uniform(-.4,.4)),2)
                elif k=='kar':heap(.56,.56,.036,lambda x,y,z,i,j,l:blob(.041,KO[(i+j+l)%3],x,y*.85,z,(1.1,.85,.95),i*7+j*3+l,.30,6,5,rnd.uniform(0,6)),3)
                else:[rod(EB,.20,.019,.013,-.17+a*.115 if 0 else -.15+(a%3)*.15,.03+l*.032,-.24+(a//3)*.052,rnd.uniform(-.1,.1)) for l in range(2) for a in range(30)]
                tube([(.20,.12,.24),(.27,.15,.05),(.27,.155,.02),(.21,.13,.24)],.005,ALU,5,1)
        for i in range(4):pic('noren',3.4,0,0,2.42,.72) if i==0 else None
        cyl(.012,.012,3.6,M('wood',0x6a4a30,.5),0,2.735,.712,8,r=(0,0,pi/2))
        for q in(-1,1):
            lathe([(.0,-.24),(.07,-.235),(.075,-.215),(.13,-.15),(.15,0),(.13,.15),(.075,.215),(.07,.235),(0,.24)],E_(0xd8301c,0,.55),q*1.98,2.55,.80,18,ang=30);[cyl(.078,.078,.03,BLK,q*1.98,2.55+w*.225,.80,14) for w in(-1,1)]
# ================================================================ dry goods: four double shelves
ys=(.16,.52,.88,1.22,1.52);SX=(-7.3,-4.75,-2.2,.35)
with grp(0):
    G4=[(['bag','bag',('bag','box'),'box','box'],[('cup','cup'),'cup','cup',('cup','box'),'cup'],['bag','bag','bag','box','box'],['cup','cup','cup','cup','cup'],'ais0'),
        ([('sau','sau'),('sau','tin'),'tin',('box','box'),'tin'],['tin',('tin','box'),('box','box'),'sau','box'],['tin','tin','tin','box','box'],['sau','sau','sau','sau','box'],'ais1'),
        ([('pet','pet'),'pet',('pet','can'),'can','can'],['canb','can','can',('sau','can'),'can'],['pet','pet','pet','pet','can'],['canb','canb','can','can','can'],'ais2'),
        (['dly',('dly','dly'),'dly',('dly','box'),'dly'],[('box','box'),'dly','dly','dly','box'],['box','box','box','dly','dly'],['dly','dly','dly','dly','dly'],'ais3')]
    for x,(L_,R_,f,b,ai) in zip(SX,G4):
        gondola(x,-4.1,1.5,L_,R_,h=1.86,w=.92,k0=int(abs(x)*3),endf=f,endb=b,ys=ys)
        for z in(-3.2,.9):
            box(.62,.36,.02,WPL,x,2.75,z,.003);[pic(ai,.6,.34,x,2.75,z+s*.0115,0 if s>0 else pi) for s in(-1,1)];[tube([(x+q,2.93,z),(x+q,H,z)],.0025,ALU,4,1) for q in(-.25,.25)]
    # bread rack and rice between the shelves and the greens
    with at(3.05,0,-2.0,0):
        for s in(0,1):
            with at(0,0,0,pi/2+s*pi):
                box(3.0,.14,.45,WPL,0,.07,.225,.004);box(3.0,1.35,.02,WPL,0,.75,.012,.003)
                for i,y in enumerate((.42,.76,1.08)):
                    with at(0,y,.03,0,1,.10):box(2.96,.018,.42-i*.05,WLT,0,-.009,.21-i*.025,.002);rail(-1.46,1.46,-.012,.426-i*.05);fill('brd',-1.45,1.45,0,.41-i*.05,2,i*3+s*2)
                if s==0:[pbox_ for pbox_ in ()]
        box(.05,.40,1.64,GRB,0,1.72,0,.003);[hcard('koukoku',-.0,1.2,0) for _ in ()];[pic('k_bread',1.6,0,q*.027,1.72,0,q*pi/2,e=(0,.5)) for q in(-1,1)];[box(.025,.2,.025,BLK,0,1.46,q*.6,.002) for q in(-1,1)]
    with at(3.05,0,.95,0):
        box(1.1,.14,1.0,WLT,0,.07,0,.004);[(pbox(f'kome{(a+l)%3}',.27,.36,.10,-.36+a*.29,.14+l*.0,-.36+l*.115,side(f'kome{(a+l)%3}',.4),0,.35)) for a in range(4) for l in range(7)];tagp('koukoku',.0,.74,.42,0,-.1,.26);box(.02,.3,.02,ALU,0,.55,.42,0)
    # weekly offer: a stack of cartons with bottles on top, facing the door
    with at(3.05,0,2.75):
        [box(.40,.26,.30,M('flat',0xb48a58,.8),-.42+a*.42,.13+l*.262,-.16+b*.32,.003) for a in range(3) for b in range(2) for l in range(2)]
        [pet((a//3)%14 if 0 else 0 if a<8 else 6,-.60+a*.078,.525,-.28+b*.075,rnd.uniform(-.2,.2),1.0) for a in range(16) for b in range(8)];box(1.26,.03,.012,ALU,0,.62,.33,.002);[pic('p_off',.5,0,-.35+i*.7,1.55,0+s*.006,0 if s>0 else pi) if i==0 else pic('q_tama',.5,0,.35,1.55,s*.006,0 if s>0 else pi) for i in(0,1) for s in(-1,1)];box(1.26,.74,.008,WPL,0,1.55,0,.002);[box(.02,1.4,.02,ALU,q*.62,1.25,0,.002) for q in(-1,1)]
# ================================================================ checkouts
def sball(x,y,z,sd,r=.11):   # a match ball: white, twelve navy pentagons edged in gold
    rr=np.random.RandomState(sd);q=np.linalg.qr(rr.normal(size=(3,3)))[0];f=(1+5**.5)/2;blob(r,M('flat',0xf1f1ed,.3),x,y,z,(1,1,1),1,0,14,9);c=np.array([x,y,z])
    I=[np.array(v)/math.hypot(1,f) for a in(-1,1) for b in(-f,f) for v in((0,a,b),(a,b,0),(b,0,a))]
    for v in I:
        nb=[w for w in I if .3<v@w<.6];t=nb[0]-v*(v@nb[0]);t/=np.linalg.norm(t);u=np.cross(v,t);nb.sort(key=lambda w:math.atan2(w@u,w@t))
        for k,(m_,R_) in enumerate(((M('flat',0xc49c50,.35),1.012),(M('flat',0x17233f,.3),1.020))):
            P=[]
            for w in nb:p=v+(w-v)*(.345 if k==0 else .30);P.append(c+q@(p/np.linalg.norm(p)*r*R_))
            C_=c+q@(v*r*R_)
            add(np.array([C_,*P]),np.array([(0,1+i,1+(i+1)%5) for i in range(5)]),m_,ang=80)
TOP=M('flat',0xcfccc4,.25);CY=0.86
def till(x,z,no,pos=1):
    with at(x,0,z):
        box(.56,CY-.02,2.5,M('flat',0xe2ded4,.4),0,CY/2,0,.01);box(.57,.12,2.51,ORN,0,CY-.16,0,.004);box(.60,.03,2.54,TOP,0,CY,0,.008);box(.565,.1,2.505,DG,0,.05,0,.004)
        box(.40,.012,.95,BLKg,-.02,CY+.02,-.70,.002);[box(.02,.05,2.5,ALU,s*.29,CY+.03,0,.004) for s in(-1,)]
        box(.36,.06,.46,DG,-.02,CY+.04,.05,.008);box(.22,.004,.22,BLKg,-.02,CY+.0725,.05,0)
        with at(.10,CY,.46,pi/2):box(.06,.42,.06,DG,0,.21,0,.004);box(.38,.27,.03,BLK,0,.50,0,.008,r=(-.12,0,0));pic('pos',.35,0,0,.5,.0185,0,-.12,e=(0,1.6),rough=.1)
        with at(-.12,CY,.52,-pi/2):box(.05,.3,.05,DG,0,.15,0,.004);box(.26,.18,.025,BLK,0,.36,0,.008);pic('pos',.23,0,0,.36,.0135,e=(0,1.6),rough=.1)
        box(.30,.16,.30,DG,.06,CY+.095,.98,.01);box(.02,1.9,.02,ALU,.2,CY+.95,1.1,.002);box(.36,.36,.06,E_(0xfff4e4,0,1.2),.2,2.62,1.1,.01);[pic(f'no{no}',.33,0,.2,2.62,1.1+s*.0315,0 if s>0 else pi,e=(0,1.6)) for s in(-1,1)]
        # chewing gum rack at the queue end
        for i,y in enumerate((.35,.55,.75)):box(.54,.012,.16,WPL,0,y,-1.34,.001);[pbox(f'bx{(i*4+a)%12}',.075,.10,.03,-.21+a*.085,y+.006,-1.32,side(f'bx{(i*4+a)%12}'),pi) for a in range(6)]
        box(.56,.8,.012,WPL,0,.45,-1.262,.002)
with grp(0):
    for i,x in enumerate((-6.9,-4.5,-2.1)):till(x,3.75,i+1)
    # self checkouts
    for i in range(3):
        with at(.05+i*.95,0,3.4,0):
            box(.62,.9,.48,M('flat',0xdcdad4,.35),0,.45,0,.012);box(.60,.03,.46,BLKg,0,.91,0,.004);box(.3,.28,.02,BLK,-.12,.55,-.242,.004)
            with at(0,.92,.10,pi):box(.08,.34,.06,DG,0,.17,0,.004);box(.40,.32,.04,DG,0,.46,0,.01,r=(-.2,0,0));pic('reji',.34,.24,0,.463,.0215,0,-.2,e=(0,1.6),rough=.1);cyl(.018,.018,.5,ALU,.16,.75,-.05,8);cyl(.03,.03,.08,E_(0x40e070,0,2),.16,1.03,-.05,10)
            box(.34,.008,.30,SS,.46 if i<2 else -.0,.8 if i<2 else .932,0,.002) if i<2 else None
    # packing tables under the window
    for x in(-7.6,-4.9,-2.2):
        box(2.3,.04,.62,WLT,x,.80,6.35,.006);[box(.04,.78,.04,ALU,x+s*1.1,.39,6.35+t*.26,.003) for s in(-1,1) for t in(-1,1)];box(2.2,.03,.5,WLT,x,.22,6.35,.004)
        cyl(.05,.05,.22,M('flat',0xe8e8e4,.5),x+.8,.93,6.45,12);box(.24,.14,.14,M('flat',0xdad6cc,.4),x-.75,.89,6.5,.01);box(.16,.10,.004,WPL,x+.3,.95,6.5,.001)
        for i in range(3):crate(x-.6+i*.6,.24,6.35,.42,.16,.32,M('flat',0xb0702c,.6))
    basketb(4.35,.05,6.35,M('flat',0xc8541a,.4),0,11);basketb(4.95,.05,6.35,M('flat',0xc8541a,.4),0,8);bx(4.05,5.25,0,.05,6.12,6.6,DG,.004)
    # trolleys nested by the door
    for i in range(6):
        with at(9.35,0,4.75+i*.24,pi):
            W=M('flat',0xb8bcc0,.3,.9);S=lambda P,r=.008:tube(P,r,W,5,2)
            for s in(-1,1):S([(s*.24,.12,.36),(s*.24,.14,-.30),(s*.24,.62,-.34),(s*.24,1.0,-.42)],.011);cyl(.055,.055,.03,BLK,s*.24,.055,.32,10,.002,(0,0,pi/2));cyl(.055,.055,.03,BLK,s*.24,.055,-.28,10,.002,(0,0,pi/2))
            tube([(-.26,1.0,-.42),(.26,1.0,-.42)],.015,ORN,8,1);S([(-.24,.60,-.34),(-.2,.62,.36),(.2,.62,.36),(.24,.60,-.34)]);S([(-.24,.30,-.32),(-.2,.27,.34),(.2,.27,.34),(.24,.30,-.32)])
            for a in range(7):S([(-.18+a*.06,.61,.36),(-.18+a*.06,.60,-.34)],.0028) if i in(0,5) else None
    # ball bin (tall wire basket)
    BX,BZ=9.3,-1.25 if 0 else 3.0
    with at(3.35,0,5.2):
        for y in(.06,.35,.65,.9):tube([(math.cos(a*pi/8)*.36,y,math.sin(a*pi/8)*.36) for a in range(17)],.007,ALU,5,1)
        [tube([(math.cos(a*pi/10)*.36,.03,math.sin(a*pi/10)*.36),(math.cos(a*pi/10)*.36,.9,math.sin(a*pi/10)*.36)],.004,ALU,4,1) for a in range(20)]
        BL=[M('flat',0xf0f0ec,.35),M('flat',0x2a5ab0,.35),M('flat',0xd8541c,.35)]
        for l in range(4):
            for a in range(5):t=a*2*pi/5+l*.6;sball(math.cos(t)*.21,.16+l*.2,math.sin(t)*.21,a*7+l)
            sball(0,.24+l*.2,0,l+50)
        tagp('koukoku',0,1.14,.34,0,-.1,.26);box(.012,.3,.012,ALU,0,.98,.345,0)
    for i,(x,z) in enumerate(((-6.0,2.35),(-3.45,2.35),(-.95,2.35),(1.75,2.2),(4.55,1.9),(4.55,-1.6),(7.75,1.9),(7.75,-1.6),(-3.45,-5.2),(3.6,-4.7))):
        with at(x,2.72,z,0 if z>-3 or 1 else 0):[pic(f'v{(i*2+(q<0))%5}',.30,0,0,0,q*.004,0 if q>0 else pi) for q in(-1,1)];cyl(.008,.008,.33,WPL,0,.512,0,6,r=(0,0,pi/2));[tube([(q*.14,.51,0),(q*.14,H-2.72,0)],.002,ALU,3,1) for q in(-1,1)]
    PN=[M('flat',c,.7) for c in(0xd3201a,0xf7f4ec,0xffd21e,0xf7f4ec,0x1f7a38,0xf7f4ec)]
    for z,x0,x1 in((3.0,-9.4,9.4),(-4.9,-8.2,8.2)):   # paper pennants
        n=int((x1-x0)/.235);prev=None
        for k in range(n):
            u=(k+.5)/n*6;y=3.42-.20*(1-(2*(u%1)-1)**2);x=x0+(k+.5)*(x1-x0)/n;prism([(-.085,0),(.085,0),(0,-.19)],.004,PN[k%6],x,y,z)
        tube([(x0+(x1-x0)*t/48,3.424-.20*(1-(2*((t/8)%1)-1)**2),z) for t in range(49)],.003,WPL,3,1)
    for i in range(4):   # empty cartons to take home
        with at(-9.35,0,6.0-i*.0):
            if i<3:box(.52,.30-.0,.38,M('flat',0xb48a58,.85),.02*(i-1),.15+i*.302,.0,.004);pic(f'dan{i}',.36,.21,.02*(i-1),.15+i*.302,-.192,pi)
    pic('hako',.42,0,-9.35,1.20,6.0,pi);box(.44,.16,.006,WPL,-9.35,1.20,6.004,.001);box(.02,.35,.02,ALU,-9.35,1.02,6.02,0)
    pic('flyer',.62,0,X0+.013,1.7,4.95,pi/2);[pic('fukuro',.30,0,x-.0,1.06,5.02) for x in()]
    for i,n in enumerate(('q_point','q_fish','q_tama')):pic(n,.7,0,X0+.013,1.75,2.4+i*.95,pi/2)
    for i,n in enumerate(('q_veg','q_point')):pic(n,.6,0,-8.6+i*5.4,1.75,Z1-.056,pi,rough=.3)
    pic('dclk',.8,0,-9.888,3.3,3.6,pi/2,e=(0,1.4))
    bx(X0,X0+.04,0,2.1,5.3,6.2,M('flat',0xd4d8d8,.4),.004);pic('wc',.18,0,X0+.042,1.6,5.75,pi/2)
area((0,1.7,Z1+.12),19.6,3.2,240,(1,1,1),(0,-.15,-1),1)
STAND=dict(rect=(-8.75,8.75,-5.85,6.45),obst=[(x-.5,x+.5,-4.45,1.85) for x in SX]+[(2.5,3.6,-3.55,-.45),(2.45,3.65,.4,1.5),(2.4,3.7,2.15,2.95),(5.3,6.7,.55,3.25),(5.3,6.7,-2.95,-.25)]+[(x-.36,x+.36,2.3,5.1) for x in(-6.9,-4.5,-2.1)]+[(-.35,2.35,3.05,3.75),(-8.8,-1.0,5.95,6.7),(3.95,5.35,6.0,6.7),(2.9,3.8,4.75,5.65)],extra=[(-6.2,4.0),(-3.8,4.0),(-1.4,4.0)])
OUT_=(7.3,1.55,7.4)
PROBE=(-.9,1.6,2.0);BOUNDS=(X0,0,Z0,X1,H,Z1)
VIEWS={'a':((7.3,1.6,6.2),(1.0,1.0,-3)),'b':((4.5,1.6,3.6),(8,.8,-2.5)),'c':((-.9,1.6,2.6),(-1.0,1.1,-6)),'d':((7.6,1.6,-4.0),(1.5,1.2,-6.6)),'e':((-8.3,1.6,2.2),(-3,1.0,5.6)),'f':((3.9,1.6,-4.9),(6.4,.9,2))}
