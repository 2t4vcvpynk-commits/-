from kit import *
random.seed(7);rnd=random.Random(17)
DK=M('wood',0x49301f,.42);DK2=M('wood',0x3a271b,.5);MD=M('wood',0x7a5231,.45);LT=M('wood',0xa87c4e,.45);HN=M('hino',0xc79a62,.34);HN2=M('hino',0xb98a55,.42);OLD=M('wood',0x5d412c,.55)
QT_=0
PL=M('plas',0xc9b184,.95);PL2=M('plas',0xd9cfb8,.95);WHT=M('flat',0xe9e7e0,.55);CEI=M('flat',0xdedbd2,.85);STO=M('ston',None,.42);QT=M('qtil',0x74452f,.38);WT=M('wtil',None,.14)
SS=M('stel',0xb9bcbe,.27,.95);SSd=M('stel',0x8f9294,.36,.95);SSr=M('stel',0xc6c9cb,.2,.95);CH=M('flat',0xd2d5d7,.08,1);IRON=M('flat',0x2b2a29,.55,.4);BLK=M('flat',0x1b1b1c,.45);BLKg=M('flat',0x101011,.12);RUB=M('clot',0x1e1e1f,.8);GAL=M('stel',0x9a9ea0,.45,.8)
WP=M('flat',0xf0efe9,.32);CER=M('flat',0xf2f0ea,.1);CERb=M('flat',0x2c3d5c,.12);CERk=M('flat',0x2a211c,.18);CERg=M('flat',0x7d8c74,.2);CERy=M('flat',0xc9a86a,.2)
TAT=M('tata',None,.7);HERI=M('clot',0x26352e,.8);INDI=M('clot',0x2c3c66,.95);REDC=M('clot',0x7e2c26,.95);GRN=M('clot',0x46573c,.95);TOW=M('clot',0xe8e6df,.98);TOWb=M('clot',0x8fb0c4,.98)
BR=M('flat',0x4c260d,.06);GR_=M('flat',0x16361f,.06);CLR=M('flat',0xb9cfc9,.05);BLU=M('flat',0x1d3f86,.07);BKG=M('flat',0x141414,.07);FRO=M('flat',0xcdd9d5,.35);RED=M('flat',0xb02a20,.35);YEL=M('flat',0xdba52a,.4);ORG=M('flat',0xd9692a,.4);GRE=M('flat',0x3f7f45,.4);PBL=M('flat',0x3a6ea0,.42);PGR=M('flat',0x8b9094,.45);PCL=M('flat',0xd4dadc,.22);BRS=M('flat',0xb58a45,.25,.9);PAP=M('flat',0xf3efe2,.8);CARD=M('flat',0xb58d5c,.85);SKIN=M('flat',0xe8d9b8,.8)
E_=lambda c,k,s:M('flat',c,.5,0,(k,s))
TUBE=E_(0xf4f8ff,0,5.5);WARM=E_(0xffd9a0,0,7);BULB=E_(0xffe2b4,0,9);LEDs=E_(0xffc984,0,4);COLD=E_(0xeaf4ff,1,3.2);ROOM=E_(0xfff2dc,1,5);STUB=E_(0xf6faff,1,5.5);HEAT=E_(0xff9a4c,0,6)
GLS=M('flat',0xffffff,.04,0,None,1);GLM=M('flat',0xffffff,.12,0,None,1);GLSf=M('flat',0xffffff,.3,0,None,1)
# ------------------------------------------------------------ repeated things
def wallX(x0,x1,y0,y1,z,s,m):  # faces s*z
    P=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)];t=TS[m['tex']];U=[(p[0]/t,p[1]/t) for p in P];quad(P if s>0 else P[::-1],m,U if s>0 else U[::-1])
def wallZ(z0,z1,y0,y1,x,s,m):
    P=[(x,y0,z0),(x,y0,z1),(x,y1,z1),(x,y1,z0)];t=TS[m['tex']];U=[(p[2]/t,p[1]/t) for p in P];quad(P if s<0 else P[::-1],m,U if s<0 else U[::-1])
def flat(x0,x1,z0,z1,y,s,m,turn=0):
    P=[(x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0)];t=TS[m['tex']];U=[(p[2]/t,p[0]/t) if turn else (p[0]/t,p[2]/t) for p in P];quad(P if s>0 else P[::-1],m,U if s>0 else U[::-1])
def isho(x,y,z,k,m,ry=0,tag=None,back=0):   # 1.8 l sake bottle; back: seen from both sides at arm's length
    r=.052;lathe([(0,0),(r-.004,0),(r,.006),(r,.235),(r*.93,.262),(r*.6,.295),(.0185,.33),(.0165,.375)] if not back else [(0,0),(r-.004,0),(r,.006),(r,.228),(r*.985,.246),(r*.90,.268),(r*.74,.288),(r*.56,.304),(.0225,.322),(.0185,.340),(.0168,.375)],m,x,y,z,28 if back else 14);lathe([(.0178,.372),(.0178,.392),(0,.394)],M('flat',[0xb8a04c,0x2a4a90,0x9c2a22,0xd8d4c4][k%4],.4),x,y,z,10)
    label('sk%d'%(k%8),r+.0006,x,y+.04,z,.165,2.5,ry);label('sen5' if k%3 else 'mark',.037,x,y+.268,z,.022,2.2,ry,5) if k%2 else None
    if back:label('sk%d'%((k+3)%8),r+.0006,x,y+.075,z,.10,1.9,ry+pi,12);label('mark' if k%3 else 'sen5',.037,x,y+.268,z,.022,2.2,ry+pi,8);lathe([(.0186,.338),(.0186,.374)],M('flat',[0xb8a04c,0x2a4a90,0x9c2a22,0xd8d4c4][k%4],.4),x,y,z,16)
    if tag:keep(x,y,z,tag,ry,.3,.03)
def keep(x,y,z,n,ry,h,r):
    with at(x,y,z,ry):pic('tag%d'%(n%15),.042,0,.004,h-.045,r+.024,0,.16,rnd.uniform(-.15,.15));tube([(0,h,r-.012),(.0,h-.006,r+.02)],.0012,RED,4,1)
def shochu(x,y,z,k,ry=0,tag=None):
    m=[BKG,BR,CLR,BLU,GR_,FRO][k%6];r=.041
    if k%3==2:P=[(0,0),(.044,0),(.047,.005),(.047,.15),(.04,.18),(.02,.2),(.0165,.215),(.0165,.245)]
    else:P=[(0,0),(r-.003,0),(r,.005),(r,.19),(r*.8,.215),(.017,.24),(.0155,.285)]
    lathe(P,m,x,y,z,12);h=P[-1][1];lathe([(.0172,h-.004),(.0172,h+.018),(0,h+.019)],[BRS,RED,BKG,WP][k%4],x,y,z,10);label('sc%d'%(k%6),P[2][0]+.0006,x,y+.035,z,.09,2.4,ry)
    if tag is not None:keep(x,y,z,tag,ry,h,.018)
def beerb(x,y,z,k,m=None):
    lathe([(0,0),(.0355,0),(.0375,.004),(.0375,.16),(.033,.19),(.0145,.225),(.0135,.262)],m or BR,x,y,z,10);lathe([(.0148,.258),(.0148,.268),(0,.27)],BRS,x,y,z,8);label(k,.038,x,y+.045,z,.07,2.6,rnd.uniform(-.3,.3)+pi*0)
def mug(x,y,z,ry=0,inv=0,seg=12):
    with at(x,y+(.13 if inv else 0),z,ry,(1,-1 if inv else 1,1)):
        lathe([(0,.004),(.034,.002),(.0385,.006),(.041,.13),(.0385,.13),(.0355,.016),(0,.014)],GLM,0,0,0,seg);tube([(.04,.105,0),(.066,.1,0),(.07,.06,0),(.061,.03,0),(.0395,.026,0)],.006,GLM,6,3)
def glass(x,y,z,h=.11,r=.032,inv=0):
    with at(x,y+(h if inv else 0),z,0,(1,-1 if inv else 1,1)):lathe([(0,.002),(r*.82,0),(r*.86,.004),(r,h),(r-.002,h),(r*.82,.012),(0,.01)],GLM,0,0,0,10)
def plates(x,y,z,n,r,m,step=.011):
    P=[(0,0),(r*.55,0)]
    for i in range(n):P+=[(r*.6,i*step+.004),(r,i*step+.018),(r-.001,i*step+.0205),(r*.62,i*step+.0095)]
    P+=[(r*.55,(n-1)*step+.008),(0,(n-1)*step+.007)];lathe(P,m,x,y,z,16)
def bowls(x,y,z,n,r,m,step=.02):
    P=[(0,0),(r*.45,0),(r*.45,.006)]
    for i in range(n):P+=[(r*.8,i*step+.03),(r,i*step+.058),(r-.003,i*step+.058),(r*.9,i*step+.045)]
    P+=[(r*.6,(n-1)*step+.02),(0,(n-1)*step+.012)];lathe(P,m,x,y,z,16)
def crate(x,y,z,w,h,d,m,ry=0,t=.008):   # open plastic box
    with at(x,y,z,ry):
        box(w,t,d,m,0,t/2,0,.001)
        for s in(-1,1):box(t,h,d,m,s*(w/2-t/2),h/2,0,.002);box(w,h,t,m,0,h/2,s*(d/2-t/2),.002);box(w+.012,.016,.016,m,0,h-.008,s*(d/2),.003);box(.016,.016,d,m,s*(w/2),h-.008,0,.003)
def tub(x,y,z,w,h,d,m,lid=None):
    loft([(w*.86,d*.86,.03,0),(w,d,.035,h-.004),(w+.012,d+.012,.04,h),(w-.01,d-.01,.034,h),(w*.84,d*.84,.03,.008)],m,x,y,z,3)
    if lid:loft([(w+.016,d+.016,.04,h-.006),(w+.016,d+.016,.04,h+.004),(w-.02,d-.02,.03,h+.009)],lid,x,y,z,3)
def itto(x,y,z,ry=0):   # square oil can
    with at(x,y,z,ry):box(.238,.35,.238,GAL,0,.175,0,.012);pic('oil',.21,.26,0,.17,.1195,rough=.35);cyl(.02,.02,.012,CH,.08,.355,.08,10)
def leg(x,z,y0,y1,m=SSd,r=.019):cyl(r,r,y1-y0,m,x,(y0+y1)/2,z,8);cyl(.024,.018,.03,BLK,x,y0+.015,z,8)
def rack(x0,x1,z0,z1,ys,m=SS,legs=1,ytop=None):   # stainless shelving
    for y in ys:box(x1-x0,.028,z1-z0,m,(x0+x1)/2,y,(z0+z1)/2,.006)
    if legs:[leg(x,z,0,ytop or max(ys)) for x in(x0+.03,x1-.03) for z in(z0+.03,z1-.03)]
def zabu(x,y,z,m,ry=0,w=.5,seed=0):
    def w_(V):
        r=np.hypot(V[:,0],V[:,2]);V=V.copy();k=V[:,1]>.03;V[k,1]-=.014*np.exp(-(r[k]/.05)**2);V[:,1]+=.004*np.sin(V[:,0]*17+seed)*np.cos(V[:,2]*13+seed)*k;return V
    loft([(w*.9,w*.9,.05,.0),(w*.985,w*.985,.05,.012),(w,w,.05,.026),(w*.97,w*.97,.05,.042),(w*.82,w*.82,.05,.054),(w*.45,w*.45,.05,.058),(w*.12,w*.12,.03,.054)],m,x,y,z,4,ry,ang=80,wob=w_)
def chair(x,z,ry):   # plain bentwood dining chair with an indigo seat
    with at(x,0,z,ry,(.92,.97,.92)):
        for s in(-1,1):
            tube([(s*.19,0,.19),(s*.185,.25,.18),(s*.18,.43,.175)],[.013,.016,.017],MD,8,2)
            tube([(s*.185,0,-.225),(s*.18,.25,-.195),(s*.18,.44,-.19),(s*.18,.62,-.21),(s*.175,.82,-.255)],[.013,.016,.018,.016,.013],MD,8,3)
            box(.022,.045,.34,MD,s*.178,.40,-.005,.005);box(.016,.024,.36,MD,s*.183,.20,-.005,.004)
        box(.34,.045,.022,MD,0,.40,.17,.005);box(.34,.045,.022,MD,0,.40,-.185,.005);box(.34,.024,.016,MD,0,.2,-.0,.004)
        loft([(.40,.39,.05,.418),(.41,.40,.055,.426),(.41,.40,.055,.436)],MD,0,0,0,3);loft([(.385,.37,.05,.434),(.39,.375,.055,.446),(.37,.355,.05,.462),(.28,.27,.05,.470)],INDI,0,0,.004,3,ang=80)
        for y,h in((.79,.075),(.64,.04)):
            surf(lambda u,v:((u-.5)*.36,y+(v-.5)*h,-.222-.02*(1-(2*u-1)**2)-(y-.62)*.2+.009),6,1,MD,(h,.36));surf(lambda u,v:((.5-u)*.36,y+(v-.5)*h,-.222-.02*(1-(2*u-1)**2)-(y-.62)*.2-.009),6,1,MD,(h,.36));surf(lambda u,v:((u-.5)*.36,y+h/2,-.222-.02*(1-(2*u-1)**2)-(y-.62)*.2+.009-.018*v),6,1,MD,(.36,.02))
def stool(x,z,ry=0):
    with at(x,0,z,ry):
        lathe([(0,.585),(.155,.585),(.165,.592),(.165,.607),(.155,.614),(0,.614)],MD,0,0,0,24);lathe([(.15,.612),(.158,.62),(.157,.638),(.14,.65),(.08,.655),(0,.655)],INDI,0,0,0,20,ang=80)
        for a in(.785,2.356,3.927,5.498):tube([(math.sin(a)*.115,.59,math.cos(a)*.115),(math.sin(a)*.17,0,math.cos(a)*.17)],[.016,.013],MD,8,1)
        lathe([(.143,.19),(.151,.19),(.151,.207),(.143,.207),(.143,.19)],BRS,0,0,0,20)
def tableset(y,rot=0,ash=0,k=0):   # what always stands on a table (local coordinates of its corner)
    lathe([(0,0),(.022,0),(.024,.004),(.021,.05),(.012,.058),(.011,.066)],M('flat',0x140a07,.08),-.05,y,0,10);lathe([(.0125,.064),(.0125,.075),(0,.077)],RED,-.05,y,0,8)
    lathe([(0,0),(.0165,0),(.0165,.058),(.0165,.06),(.013,.066),(0,.067)],RED,.0,y,.012,10);lathe([(0,0),(.016,0),(.017,.05),(.012,.055)],PCL,.045,y,-.004,8);lathe([(.0125,.053),(.0125,.066),(0,.068)],CH,.045,y,-.004,8)
    with at(.115,y,.005,.1+k*.2):   # chopsticks in their box
        box(.075,.1,.06,DK,0,.05,0,.004)
        for i in range(9):tube([(-.026+i%5*.013,.08,-.014+i//5*.022),(-.024+i%5*.0135,.158+i%3*.006,-.016+i//5*.024)],.0028,LT,4,1)
    with at(-.145,y,-.02,-.2+k*.13):box(.1,.012,.03,DK,0,.006,.0,.002);pic('stand' if k%2 else 'menu',.1,0,0,.081,-.002,rx=-.12);box(.1,.136,.002,M('flat',0x5a1d1a,.6),0,.081,-.0045,.0003,r=(-.12,0,0))
    if ash:lathe([(0,.006),(.036,.006),(.04,.024),(.044,.024),(.042,0),(0,0)],GLS,.2,y,.05,14)
def menubook(x,y,z,ry):
    with at(x,y,z,ry):box(.15,.006,.21,M('flat',0x4a1a18,.5),0,.003,0,.001);pic('menu',.146,.206,0,.0065,0,0,-pi/2,rough=.4)
def lantern(x,y,z,name,s,ytop,on=0,st=1.0):
    P=[(.062+.088*math.sin(pi*(i/16)**.92)-(.004 if i%2 else 0),(i/16-.5)*.40) for i in range(17)]
    with at(x,y,z,0,s):
        lathe(P,M('prt',0xf2b8a8,.7,0,(on,st)),0,0,0,20,uv=PR[name],ang=30);lathe([(0,.205),(.066,.205),(.068,.2),(.068,.222),(.05,.232),(0,.232)],BKG,0,0,0,16);lathe([(.066,-.2),(.068,-.222),(.066,-.226),(.03,-.222),(.03,-.205)],BKG,0,0,0,16);tube([(0,.23,0),(0,.262,0)],.004,IRON,5,1)
        tube([(0,-.22,0),(0,-.27,0),(.004,-.33,0)],[.004,.011,.014],RED,6,2)
    tube([(x,y+.25*s,z),(x,ytop,z)],.0025,BLK,4,1)
def pendant(x,z,yb,ytop,m=None,r=.15):
    m=m or M('flat',0x2a2320,.5);lathe([(r,0),(r*.97,.022),(r*.78,.075),(r*.4,.125),(.03,.15),(.022,.19)],m,x,yb,z,24);lathe([(.021,.19),(.03,.148),(r*.39,.121),(r*.76,.072),(r*.95,.02),(r-.001,.0)],M('flat',0xf3e8d2,.6),x,yb,z,24);lathe([(0,.03),(.02,.034),(.031,.055),(.026,.08),(.013,.1),(.013,.12)],BULB,x,yb,z,12)
    cyl(.02,.022,.05,BLK,x,yb+.205,z,10);tube([(x,yb+.22,z),(x,ytop,z)],.003,BLK,5,1);lathe([(0,0),(.045,0),(.045,-.012),(.03,-.028),(0,-.028)][::-1],BLK,x,ytop,z,14)
def outlet(x,y,z,ry):
    with at(x,y,z,ry):box(.07,.118,.008,WP,0,0,0,.003);[box(.022,.026,.003,WP,0,s*.02,.004,.001) for s in(-1,1)];[box(.002,.008,.001,BLK,t*.005,s*.02,.0062,0) for s in(-1,1) for t in(-1,1)]
def sconce(x,y,z,ry):pass
def screw(*a):pass
