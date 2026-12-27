# 별빛거리, the starlight street: x -28..28 along the street, fronts at z = -4.6 and +4.6, stalls down the middle; subway exit in the west, steps to the hill in the east
from krcom import *
Z=4.6;X0,X1=-28,28
BRK=[M('bric',0x8a4a38,.8),M('bric',0xb9a58c,.8),M('bric',0x5a4a46,.8)];TIL=[M('wtil',0xd8d4ca,.25),M('wtil',0x7a6a5c,.25)];PLS=[M('plas',0xd9d0c2,.9),M('plas',0xb8c0c0,.9),M('plas',0xe4cfc4,.9)];PNL=[M('flat',0x2c3034,.35),M('flat',0xe6e4de,.4),M('flat',0x8a7a6c,.4)]
LITs=E_(0xfff4e2,0,3.4)
# ================================================================ ground
with grp(0):
    HX0,HX1,HZ=-27.8,-23.9,1.2   # the opening of the subway stairs
    def pave(x0,x1,z0,z1,m):fl(x0,x1,z0,z1,0,m,1.0)
    for a,b,c,d in((-29.6,HX0,-Z-.2,Z+.2),(HX0,HX1,-Z-.2,-HZ),(HX0,HX1,HZ,Z+.2),(HX1,X1+.1,-Z-.2,-2.9),(HX1,X1+.1,2.9,Z+.2)):pave(a,b,c,d,GRA)
    pave(HX1,X1+.1,-2.9,-1.3,GRA3);pave(HX1,X1+.1,1.3,2.9,GRA3);pave(HX1,X1+.1,-1.3,1.3,GRA2)
    J=M('flat',0x4a4846,.8)
    for z in np.arange(-4.5,4.6,.6):
        if abs(z)>1.35:box(X1-HX1,.0032,.006,J,(X1+HX1)/2,.0,z,0)
    [box(.006,.0032,1.55,J,x,0,s*2.1,0) for s in(-1,1) for x in np.arange(HX1+.4,X1,.9)];[box(.006,.0032,1.7,J,x,0,s*3.75,0) for s in(-1,1) for x in np.arange(HX1+.4,X1,.6)];[box(.006,.0032,2.6,J,x,0,0,0) for x in np.arange(HX1+.4,X1,1.2)]
    for s in(-1,1):bx(HX1,X1,-.01,.004,s*1.32-.06,s*1.32+.06,M('stel',0x4c5052,.5,.8),0)
    for x,z in((-15,2.2),(2,-2.3),(18.5,2.4)):cyl(.33,.33,.008,M('stel',0x4a4c4e,.5,.8),x,.002,z,24,0);[cyl(r,r,.010,M('stel',0x37393b,.55,.8),x,.002,z,24,0) for r in(.27,)]
# ================================================================ the buildings
def unit(x,y,z,ry):   # outdoor half of an air conditioner
    with at(x,y,z,ry):box(.78,.58,.30,WPL,0,.29,.15,.02);cyl(.21,.21,.012,DKM,-.10,.29,.306,16,0,r=(pi/2,0,0));[box(.44,.006,.008,LG,-.10,.13+i*.053,.315,0) for i in range(7)];box(.9,.04,.36,STEEL,0,-.02,.17,0)
def shop(xc,s,w,sig,sw,wall,nf,lit,seed,door=0,trim=None,hoard=None,goods=None,wn=None,aw=None,tone=(1,.95,.86),e=105):
    """s=-1: on the north side, looking to +z"""
    rr=random.Random(seed);tr=trim or DKM;H=3.55+nf*2.9+.5
    with at(xc,0,s*Z,0 if s<0 else pi):
        h=w/2
        # shop floor behind glass
        D_=2.0;fl(-h+.3,h-.3,-D_,0,.012,M('vinl',0xd8d2c6,.16));wallX(-h+.3,h-.3,0,3.05,-D_,1,side(sw,.8));pic(sw,w-1.0,2.5,0,1.42,-D_+.012,rough=.7,e=(0,.55));wallZ(-D_,0,0,3.05,-h+.3,1,side(sw,.8));wallZ(-D_,0,0,3.05,h-.3,-1,side(sw,.8));flat(-h+.3,h-.3,-D_,0,3.05,-1,WHm)
        for q in np.linspace(-h+1.3,h-1.3,max(2,round(w/2.6))):box(.16,.02,1.5,LITs,q,3.04,-1.0,0)
        area((0,3.0,-.9),w-1.6,.9,e*1.1,tone,(0,-1,.12));area((0,3.0,-.75),w-1.6,.7,e*1.5,tone,(0,-.75,.65));area((0,2.6,-.35),w-1.2,.3,e*.8,tone,(0,-.25,1))
        # front: plinth, frames, glass, door
        dx=door*w*.28;dw=1.7;fr=tr
        for a,b in((-h+.28,dx-dw/2),(dx+dw/2,h-.28)):
            if b-a<.3:continue
            bx(a,b,0,.34,-.10,.02,fr,.004);bx(a,b,2.72,2.80,-.08,.0,fr,0);n=max(1,round((b-a)/1.5));[bx(a+(b-a)*i/n-.03,a+(b-a)*i/n+.03,.34,2.75,-.08,.0,fr,0) for i in range(n+1)];quad([(a,.34,-.04),(b,.34,-.04),(b,2.73,-.04),(a,2.73,-.04)],GLS)
            if goods:goods(a+.25,b-.25,rr)
        bx(dx-dw/2-.04,dx+dw/2+.04,2.55,2.80,-.10,.03,fr,.004);bx(dx-dw/2,dx+dw/2,.0,.018,-.3,.32,M('clot',0x2a2a2c,.95),0)
        [bx(-q*h-(.0 if q>0 else .3),-q*h+(.3 if q>0 else .0),0,3.55,-.12,.05,wall,.006) for q in(-1,1)]
        # sign
        bx(-h,h,2.80,3.60,-.10,.06,side(sig,.4),.004);sw_=min(w-.5,4.6);signbox(sig,sw_,0,3.20,.11,0,1.15,.12,side(sig,.4));area((0,3.2,.24),sw_*.9,.6,34,tuple(float(v)*.7+.3 for v in np.array(avg(sig))/max(avg(sig))),(0,-.45,1))
        if aw:
            for i in range(int(w/.3)):
                a=-h+.1+i*(w-.2)/int(w/.3);b=a+(w-.2)/int(w/.3);m=M('clot',aw if i%2 else 0xf4f0e8,.85);quad([(a,2.62,.95),(b,2.62,.95),(b,2.98,.12),(a,2.98,.12)],m);quad([(b,2.61,.95),(a,2.61,.95),(a,2.97,.12),(b,2.97,.12)],m);quad([(a,2.48,.95),(b,2.48,.95),(b,2.62,.95),(a,2.62,.95)],m);quad([(b,2.48,.949),(a,2.48,.949),(a,2.62,.949),(b,2.62,.949)],m)
        # storeys
        wallX(-h,h,3.55,H,0,1,wall);[wallZ(-3.2,0,3.55,H,q*h,q,wall) for q in(-1,1)];bx(-h,h,H-.02,H+.10,-3.2,.10,tr if nf%2 else GRA,.01)
        for f in range(nf):
            y=3.55+f*2.9;bx(-h,h,y+.02,y+.14,0,.07,GRA if wall['tex']!='flat' else tr,.004);n=max(2,round(w/2.2));ww=(w-.7)/n;big=wn and wn[f]==1
            for i in range(n):
                c=-w/2+.35+ww*(i+.5);W=ww-(.12 if big else .7);hh=2.0 if big else 1.45;yc=y+(1.45 if big else 1.55);on=lit[f] if lit[f]<8 else 5;k=on if rr.random()<(.86 if big else .62) else 5
                pic(f'wn{k}',W,hh,c,yc,.012,rough=.12,e=(0,.95 if k!=5 else .05));[bx(c+q*W/2-.035,c+q*W/2+.035,yc-hh/2,yc+hh/2,0,.075,tr,0) for q in(-1,1)];[bx(c-W/2-.035,c+W/2+.035,yc+q*hh/2-.035,yc+q*hh/2+.035,0,.085 if q>0 else .14,tr,0) for q in(-1,1)];bx(c-.018,c+.018,yc-hh/2,yc+hh/2,0,.05,tr,0);W>1.6 and bx(c-W/2,c+W/2,yc+.32,yc+.35,0,.045,tr,0)
                if not big and rr.random()<.30:unit(c,y+.24,.02,0)
            k=lit[f]
            if k!=5 and k<8:area((0,y+1.5,.2),w*.7,1.2,7,(1,.86,.66) if k!=1 else (.9,.4,1),(0,-.15,1))
        cyl(.045,.045,H-3.6,STEEL,h-.12,(H+3.6)/2,.06,8,0);cyl(.03,.03,H-3.6,DKM,-h+.16,(H+3.6)/2,.05,6,0)
        if hoard:signbox(hoard,w-1.2,0,H+(w-1.2)/PR[hoard][4]/2+.35,-.5,0,.9,.2,lamp=60);[bx(q-.05,q+.05,H,H+.5,-.6,-.4,STEEL,0) for q in(-h+1.2,0,h-1.2)]
def blade(n,x,s,y,w=.80,e=1.2,lamp=16):   # a sign standing out from the wall, readable along the street
    h=w/PR[n][4]
    with at(x,0,s*(Z-.10-w/2-.12),0):
        signbox(n,w,0,y+h/2,0,pi/2,e,.17,both=1);[bx(-.02,.02,y+h*q-.02,y+h*q+.02,min(s*(w/2),s*(w/2+.3)),max(s*(w/2),s*(w/2+.3)),STEEL,0) for q in(.15,.85)]
    if lamp:
        c=np.array(avg(n));c=c/c.max();c=tuple(float(v)*.75+.25 for v in c);[area((x+q*.14,y+h/2,s*(Z-.2-w/2)),w*.9,h*.9,lamp,c,(q,-.2,0)) for q in(-1,1)]
def disp_box(names):
    def f(a,b,rr):
        n=int((b-a)/.9)
        for i in range(n):
            x=a+(b-a)*(i+.5)/n;H=rr.choice([.55,.75,.95]);bx(x-.34,x+.34,.0,H,-.95,-.35,WPL,.01)
            for j in range(3):
                nm=names[(i+j)%len(names)];col=side(nm,.35);[loft([(.05,.05,.02,0),(.05,.05,.02,.12),(.02,.02,.01,.14),(.02,.02,.01,.17)],col,x-.2+j*.2,H,-.55-k*.18,3) for k in(0,1)]
    return f
def disp_poster(names):
    def f(a,b,rr):
        n=max(1,int((b-a)/1.5))
        for i in range(n):x=a+(b-a)*(i+.5)/n;nm=names[i%len(names)];box(.84,1.2,.03,WPL,x,1.32,-.16,.004);pic(nm,.80,1.12,x,1.32,-.142,e=(0,.75),rough=.3)
    return f
def disp_dummy(cs):
    def f(a,b,rr):
        n=max(1,int((b-a)/.95))
        for i in range(n):
            x=a+(b-a)*(i+.5)/n;c=M('clot',cs[i%len(cs)],.9);c2=M('clot',cs[(i+2)%len(cs)],.9);cyl(.16,.18,.06,DKM,x,.05,-.6,16);cyl(.012,.012,.5,STEEL,x,.3,-.6,6,0)
            loft([(.36,.30,.1,.42),(.30,.24,.1,.78),(.24,.18,.08,1.0)],c2,x,0,-.6,5);loft([(.25,.18,.08,.98),(.34,.21,.09,1.18),(.40,.20,.09,1.36),(.16,.13,.06,1.47)],c,x,0,-.6,5);cyl(.045,.055,.10,SKIN,x,1.51,-.6,10,0);[tube([(x+q*.19,1.38,-.6),(x+q*.25,1.12,-.58),(x+q*.23,.90,-.52)],[.05,.04,.03],c,8,3) for q in(-1,1)]
    return f
def disp_claw(a,b,rr):
    n=max(1,int((b-a)/.95))
    for i in range(n):
        x=a+(b-a)*(i+.5)/n;c=M('flat',[0xe84a9a,0x4a8ae8,0xf0b030][i%3],.3);bx(x-.4,x+.4,0,.75,-1.2,-.4,c,.02);bx(x-.4,x+.4,1.75,2.05,-1.2,-.4,c,.02);[bx(x+q*.38-.02,x+q*.38+.02,.75,1.75,z-.02,z+.02,STEEL,0) for q in(-1,1) for z in(-1.18,-.42)];box(.72,.02,.7,E_(0xffffff,0,3),x,1.74,-.8,0);area((x,1.7,-.8),.6,.6,9,(1,.95,1));[blob(.085,PRD([0xffb0c8,0xfff0d8,0xa8d0ff,0xc8a070,0xffe070][k%5],.8),x-.27+(k%4)*.18,.84+(k//8)*.12,-1.05+(k//4%2)*.3,(1,.9,1),k,.12,7,4) for k in range(12)];quad([(x-.38,.75,-.41),(x+.38,.75,-.41),(x+.38,1.75,-.41),(x-.38,1.75,-.41)],GLS);box(.3,.16,.12,DKM,x,.82,-.36,.02)
def disp_tables(a,b,rr):
    for i in range(max(1,int((b-a)/1.7))):
        x=a+.7+i*1.6
        if x>b-.4:break
        cyl(.36,.36,.04,OAKP,x,.74,-.85,20);cyl(.03,.03,.72,DKM,x,.36,-.85,8,0);[(cyl(.17,.17,.05,LEAt,x+q*.52,.46,-.85,14),cyl(.02,.02,.44,DKM,x+q*.52,.22,-.85,6,0)) for q in(-1,1)];lathe([(0,0),(.03,0),(.04,.08),(.036,.08),(0,.02)],CER,x+.08,.76,-.8,12)
N_=[(7,'f12','sw3',PNL[0],2,(0,3),disp_tables,dict(door=1,wn=(1,1),trim=M('wood',0x3a2a1e,.5),tone=(1,.84,.62))),
 (9,'f0','sw0',PNL[1],3,(4,3,2),disp_box(['f0','ps1','f13']),dict(hoard='hb1',wn=(1,0,0),tone=(1,.90,.90),e=150)),
 (8,'f3','sw2',PNL[0],2,(2,2),disp_poster(['ps3']),dict(wn=(1,1),tone=(1,.97,.94),e=130)),
 (6,'f5','sw4',BRK[1],3,(7,3,3),None,dict(aw=0xf0a818,tone=(1,.93,.76))),
 (9,'f7','sw1',PLS[1],3,(1,1,2),disp_box(['f7','ps2','f6']),dict(wn=(1,0,0),e=130)),
 (8,'f13','sw6',PLS[2],2,(4,6),disp_dummy([0xf0c8d4,0xffffff,0xc8d8f0,0xe8d8b8]),dict(door=-1,tone=(1,.90,.92))),
 (9,'f9','sw5',BRK[2],3,(1,0,3),disp_claw,dict(wn=(0,1,0),tone=(.95,.75,1),e=120))]
S_=[(7,'f4','sw1',TIL[0],3,(2,2,3),None,dict(tone=(.96,1,.97),e=130)),
 (8,'f6','sw7',BRK[0],2,(0,0),None,dict(door=1,wn=(1,1),tone=(1,.78,.5),e=120)),
 (7,'f2','sw8',PNL[1],3,(3,8,2),disp_poster(['ps0','ps5']),dict(door=-1,wn=(1,0,0),tone=(1,.93,.86),e=140)),
 (9,'f1','sw1',TIL[1],3,(4,2,6),disp_box(['ps2','f1']),dict(hoard='hb0',wn=(1,1,0),e=140)),
 (8,'f8','sw3',PLS[0],2,(3,3),disp_poster(['ps6','ps5']),dict(aw=0x3a6a8a,tone=(1,.86,.66))),
 (8,'f10','sw2',PNL[2],3,(2,6,3),disp_poster(['ps6','ps2']),dict(wn=(1,0,0),e=120)),
 (9,'f11','sw5',BRK[1],2,(7,3),disp_box(['f11','f5','f9']),dict(aw=0xd8503a,tone=(1,.93,.80),e=120))]
with grp(0):
    for s,L in((-1,N_),(1,S_)):
        x=X0
        for i,(w,a,b,m,nf,lt,g,kw) in enumerate(L):shop(x+w/2,s,w,a,b,m,nf,lt,i*7+(s>0)*50+3,goods=g,**kw);x+=w
    # blades: north then south
    for n,x,y,w in(('b0',-21.2,3.75,1.0),('v10',-12.2,3.8,.85),('v5',-19.6,6.9,.75),('b2',-4.2,3.75,1.0),('v4',-11.6,7.3,.75),('v0',1.9,4.0,.85),('v6',7.6,6.6,.75),('v8',10.8,3.8,.80),('b1',18.8,3.75,1.0),('v9',26.8,3.8,.85)):blade(n,x,-1,y,w)
    for n,x,y,w in(('v3',-21.2,3.8,.85),('v7',-20.4,6.6,.75),('v1',-13.2,3.9,.9),('v2',-6.2,3.8,.85),('v11',2.8,3.8,.85),('b3',10.8,3.75,1.0),('v0',11.4,6.4,.75),('v8',18.8,3.9,.80),('v5',26.6,3.9,.80)):blade(n,x,1,y,w)
# ================================================================ the closed ends of the street
with grp(0):
    wallZ(-Z-.1,Z+.1,0,13,-29.5,1,BRK[0]);bx(-29.5,-29.3,3.1,3.5,-Z,Z,GRA,.01)
    for f in range(3):
        for i in range(4):
            z=-3.3+i*2.2;y=5.0+f*2.7;pic(f'wn{(i*3+f)%4 if (i+f)%3 else 5}',1.5,1.5,-29.485,y,z,pi/2,rough=.15,e=(0,.8 if (i+f)%3 else .04));[bx(-29.5,-29.42,y+q*.76-.04,y+q*.76+.04,z-.8,z+.8,GRA,0) for q in(-1,1)]
    signbox('hb1',4.4,-29.35,2.0,0,pi/2,.9,.1,lamp=26)
    # subway: walls of the opening, stairs down to the west, rails, glass roof
    TW=M('wtil',0xe6e6e0,.2);wallX(HX0,HX1,-3.6,0,-HZ,1,TW);wallX(HX0,HX1,-3.6,0,HZ,-1,TW);n=18;wd=(HX1-HX0)/n
    for i in range(n):bx(HX1-(i+1)*wd,HX1-i*wd+.02,-3.6,-(i+1)*.18+.0,-HZ,HZ,GRA3,0);bx(HX1-i*wd-.05,HX1-i*wd+.004,-(i+1)*.18-.0,-(i+1)*.18+.004,-HZ+.02,HZ-.02,YEL,0)
    [ (bx(HX0,HX1,0,.95,q*HZ-.07,q*HZ+.07,GRA2,.01),bx(HX0,HX1,.95,1.0,q*HZ-.09,q*HZ+.09,STEEL,.01)) for q in(-1,1)];bx(HX0-.14,HX0,-3.6,2.7,-HZ-.1,HZ+.1,TW,0);area((-26.6,-1.0,0),1.6,1.6,60,(.96,1,.98),(.5,-.5,0));box(.03,.9,1.8,E_(0xf2fff8,0,2.4),-27.62,-1.6,0,0)
    for x in(HX0+.1,-25.9,HX1-.05):[bx(x-.04,x+.04,1.0,2.62,q*HZ-.04,q*HZ+.04,STEEL,0) for q in(-1,1)];bx(x-.04,x+.04,2.60,2.70,-HZ-.25,HZ+.25,STEEL,0)
    quad([(HX0,2.72,HZ+.3),(HX1+.25,2.72,HZ+.3),(HX1+.25,2.72,-HZ-.3),(HX0,2.72,-HZ-.3)],GLSf);quad([(HX1+.25,2.72,HZ+.3),(HX0,2.72,HZ+.3),(HX0,2.72,-HZ-.3),(HX1+.25,2.72,-HZ-.3)],GLSf);signbox('m0',2.5,HX1+.12,2.98,0,pi/2,1.1,.12,lamp=14)
    [tac('d',HX1+.25+i*.3,z,pi/2) for i in(0,1) for z in np.arange(-1.05,1.1,.3)]
    with at(-22.9,0,-2.1,.35):box(.10,2.2,.10,STEEL,-.55,1.1,0,.01);box(.10,2.2,.10,STEEL,.55,1.1,0,.01);box(1.2,.85,.07,DKM,0,1.55,0,.01);pic('m2',1.12,.76,0,1.55,.037,e=(0,.8),rough=.2)
    # the gate of lights
    gx=-20.6
    for q in(-1,1):lathe([(.0,0),(.20,0),(.20,.5),(.10,.56),(.085,3.9),(.14,3.95),(0,4.0)],M('flat',0x3a2a5a,.35),gx,0,q*3.95,14);point((gx,3.7,q*3.6),.1,18,(1,.7,.9))
    signbox('gt',5.4,gx,4.62,0,pi/2,1.35,.22,M('flat',0x3a2a5a,.35),lamp=34,both=1);[tube([(gx,3.95,q*3.95),(gx,4.9+.0,q*3.4),(gx,5.6,q*1.6),(gx,5.72,0)],.05,M('flat',0xffd070,.3,.8),8,4) for q in(-1,1)]
    for i in range(19):a=-1+i/9;z=a*3.8;y=5.80-1.75*abs(a)**2.4;[bulb(gx+q*.10,y,z,0xffe2a0,8,.03) for q in(-1,1)]
    for q in(-1,1):lathe([(0,0)]+[(0.0,0)],GRA,0,-9,0,4) if 0 else None
    # steps to the hill
    steps(25.6,28.9,-2.6,2.6,9,.165,GRA3,nose=GRA2);bx(28.8,29.6,0,1.49,-Z,Z,GRA3,0)
    for q in(-1,1):
        z=q*2.75;bx(25.4,29.6,0,.6,z-.14,z+.14,GRA2,.01);prism([(0,0),(4.2,0),(4.2,1.6),(0,.02)],.28,GRA2,25.4,.6,z);tube([(25.5,.95,z),(25.6,1.45,z),(29.2,3.0,z)],.028,STEEL,8,1);[cyl(.018,.018,.9,STEEL,25.6+i*.9,.98+i*.40,z,6,0) for i in range(5)]
        bx(25.4,29.6,0,3.6,min(q*2.9,q*4.6),max(q*2.9,q*4.6),PLS[0],0)
    pic('mu0',3.6,2.08,27.4,2.3,-2.895,0,rough=.7);pic('mu1',3.6,2.08,27.4,2.3,2.895,pi,rough=.7);[(lathe([(0,0),(.09,0),(.045,.3),(.035,2.5),(0,2.52)],DKM,xx,yy,q*2.75,10),lathe([(.0,2.48),(.13,2.52),(.14,2.76),(0,2.80)],E_(0xffdcae,0,4),xx,yy,q*2.75,12),point((xx,yy+2.62,q*2.6),.1,70,(1,.80,.55))) for q in(-1,1) for xx,yy in((25.5,.58),(29.0,2.1))];garland((25.4,4.3,-2.9),(27.2,4.2,2.9),.5,.5,9);garland((27.2,4.2,2.9),(29.2,4.6,-2.9),.5,.5,9);signbox('h0',2.3,25.2,3.55,-3.6,-pi/2,1.0,.08,M('wood',0x3a2a1e,.5),lamp=20);[bx(25.16,25.24,0,3.3,-3.6+q*.95-.04,-3.6+q*.95+.04,M('wood',0x3a2a1e,.5),.004) for q in(-1,1)]
    [tree(27.6,1.5,q*4.6,6.4,31+q,r=1.5,n=620) for q in(-1,1)]
# ================================================================ lights over the street, lamp posts, small things
with grp(0):
    k=0
    for i in range(12):
        x=-18.4+i*3.75;garland((x,6.2,-Z),(x+1.9,6.2,Z),.75,.58,7,lit=2);garland((x+1.9,6.2,Z),(x+3.75,6.2,-Z),.75,.58,7,lit=2) if i<11 else None
    for i,(x,s) in enumerate(((-16.2,1),(-8.6,-1),(-.4,1),(8.2,-1),(14.6,1),(22.8,-1))):
        z=s*3.15;lathe([(0,0),(.13,0),(.13,.35),(.055,.42),(.045,3.3),(.0,3.32)],DKM,x,0,z,12);lathe([(.05,3.3),(.16,3.36),(.17,3.62),(.05,3.72),(0,3.74)],E_(0xffe6c0,0,3.6),x,0,z,14);lathe([(.19,3.66),(.05,3.80),(0,3.82)],DKM,x,0,z,14);point((x,3.5,z),.12,75,(1,.86,.64))
    for x,z,n,r in((-22.6,3.6,'ps6',.5),(-13.8,-3.7,'ps1',-.3),(-3.2,3.7,'ps5',2.8),(4.5,-3.7,'ps5',.2),(15.6,3.7,'ps6',3.0),(-16.8,3.75,'ps4',2.7)):aboard(n,x,z,r,.46)
    for x,z,k in((-20.9,-3.8,1),(-20.2,-3.9,0),(11.6,3.9,0),(12.3,3.95,1),(24.0,3.9,0)):pot(x,z,1.25,k,int(x*3)&15,.2)
    for x,z in((-9.6,2.15),(7.4,-2.1),(19.0,2.2)):lathe([(0,0),(.19,0),(.21,.62),(.17,.66),(.17,.60),(0,.55)],M('stel',0x5a6064,.45,.7),x,0,z,16);blob(.13,PRD(0xe8e4da,.8),x,.62,z,(1,.5,1),3,.3)
# ================================================================ the stalls
CARTs=[0xc8ccce,0xd8d4c8]
def skewer(x,y,z,L,ry=0,rx=0):
    with at(x,y,z,ry,1,rx):cyl(.0025,.0025,L,PRD(0xdcc08c,.8),0,L/2,0,4,0)
def stall(k,x,s,col,col2):
    """front counter towards s*z"""
    with at(x,0,0,0 if s>0 else pi):
        m=M('stel',0xb8bcbe,.34,.85);W=2.4
        bx(-W/2,W/2,.20,.90,.18,.78,m,.012);bx(-W/2-.05,W/2+.05,.90,.94,.10,.92,M('stel',0xc8cbcd,.25,.9),.006);bx(-W/2+.06,W/2-.06,.28,.84,.782,.792,M('flat',col,.45),0);pic(f's{k}',1.95,.56,0,.56,.796,rough=.45)
        [cyl(.14,.14,.05,DKM,q*.95,.14,z,14,.004,r=(0,0,pi/2)) for q in(-1,1) for z in(.3,.66)];[bx(q*(W/2-.03)-.022,q*(W/2-.03)+.022,.0 if z<0 else .9,2.25,z-.022,z+.022,STEEL,0) for q in(-1,1) for z in(-.78,.80)]
        bx(-W/2,W/2,.0,.86,-.80,-.74,M('flat',col,.5),0);bx(-W/2,W/2,.86,.90,-.86,-.55,m,.004)
        # canopy: a pitched tarpaulin with a frill
        a=M('clot',col,.8);b=M('clot',col2,.8);n=8
        for i in range(n):
            u=-W/2-.25+i*(W+.5)/n;v=u+(W+.5)/n;mm=a if i%2 else b
            for z0,y0,z1,y1 in((1.30,2.12,0,2.62),(0,2.62,-1.0,2.20)):quad([(u,y0,z0),(v,y0,z0),(v,y1,z1),(u,y1,z1)],mm);quad([(v,y0-.006,z0),(u,y0-.006,z0),(u,y1-.006,z1),(v,y1-.006,z1)],mm)
            quad([(u,1.92,1.30),(v,1.92,1.30),(v,2.12,1.30),(u,2.12,1.30)],mm);quad([(v,1.92,1.297),(u,1.92,1.297),(u,2.12,1.297),(v,2.12,1.297)],mm)
        pic(f's{k}',1.7,.40,0,2.03,1.304,rough=.5,e=(0,.35));[pic(f's{k}',1.0,.27,q*(W/2+.262),2.27,.2,q*pi/2,rough=.5) for q in(-1,1)] if 0 else None
        for q in(-.8,0,.8):cyl(.003,.003,.42,CABLE,q,2.12,.42,4,0);bulb(q,1.86,.42,0xffe4b0,11,.045);point((q,1.80,.46),.05,17,(1,.80,.55))
        with at(.86,.94,.70,.0,1,-.12):box(.40,.30,.012,WPL,0,.16,0,.002);pic(f'p{k}',.38,.28,0,.16,.0068,rough=.4)
        y=.945;rr=random.Random(k)
        if k==0:
            cyl(.46,.46,.03,IRON,-.25,y+.015,.44,32,.004);cyl(.44,.44,.004,M('flat',0x3a2c18,.08),-.25,y+.032,.44,32,0);[lathe([(0,0),(.075,0),(.082,.010),(.074,.020),(0,.022)],PRD([0xd89a3c,0xc8842c,0xe0aa50][i%3],.35),-.25+math.cos(i*1.05)*.27*(i>0),y+.035,.44+math.sin(i*1.05)*.27*(i>0),12) for i in range(7)];[blob(.05,PRD(0xf2e6cc,.8),.42+(i%3)*.10,y+.03,.30+(i//3)*.11,(1,.6,1),i,.1,7,4) for i in range(9)]
        elif k==1:
            for x_,c in((-.55,0xc8301a),(.15,0xb82a14)):
                loft([(.62,.50,.03,0),(.64,.52,.03,.07),(.60,.48,.03,.07),(.58,.46,.03,.02)],SS,x_,y,.42,3);bx(x_-.29,x_+.29,y+.02,y+.045,.19,.65,M('flat',c,.12),0)
                for i in range(46):cyl(.013,.013,.075,PRD([0xe8583a,0xf07a50,0xd84428][i%3],.2),x_+rr.uniform(-.25,.25),y+.052+rr.uniform(0,.012),.42+rr.uniform(-.2,.2),6,.003,r=(pi/2,rr.uniform(0,3.1),0))
                for i in range(10):prism([(-.04,-.02),(.04,-.02),(-.04,.03)],.006,PRD(0xe0a058,.4),x_+rr.uniform(-.24,.24),y+.062,.42+rr.uniform(-.18,.18),rr.uniform(0,3),rx=-pi/2+.2)
            [lathe([(0,0),(.035,0),(.045,.09),(.043,.09),(0,.01)],WP,.62,y+i*.022,.32,10) for i in range(5)]
        elif k==2:
            bx(-1.0,.55,y,y+.16,.28,.60,M('flat',0xffffff,.4),.01)
            for i in range(26):
                x_=-.95+(i%13)*.118;z_=.36+(i//13)*.16;skewer(x_,y+.14,z_,.30);c=[0xd81a2a,0xd81a2a,0x3a8a3a,0xe83048,0xf08a1a,0x5a2a6a][i%6];[blob(.026,PRD(c,.08),x_,y+.205+j*.044,z_,(1,1.05,1),i*5+j,.05,8,5) for j in range(5)]
            quad([(-1.05,y,.66),(.6,y,.66),(.6,y+.5,.60),(-1.05,y+.5,.60)],GLS)
        elif k==3:
            bx(-1.0,.5,y,y+.10,.24,.62,SS,.008)
            for i in range(9):
                x_=-.92+i*.17;skewer(x_,y+.08,.42,.56);P=[(x_+math.cos(t)*.034,y+.16+t*.0066,.42+math.sin(t)*.034) for t in np.arange(0,2*pi*9,.62)];tube(P,.0085,PRD([0xe8b048,0xdc9c34][i%2],.4),4,1)
            blob(.11,PRD(0xc8a468,.7),.40,y+.06,.36,(1.2,.8,.9),2)
        elif k==4:
            loft([(1.3,.42,.02,0),(1.34,.46,.02,.14),(1.28,.40,.02,.14),(1.26,.38,.02,.05)],IRON,-.25,y,.42,3);bx(-.87,.37,y+.05,y+.07,.23,.61,E_(0xff5a1a,0,2.2),0);[cyl(.003,.003,.42,STEEL,-.85+i*.06,y+.135,.42,4,0,r=(pi/2,0,0)) for i in range(21)];area((-.25,y+.10,.42),1.1,.3,5,(1,.35,.1),(0,1,0))
            for i in range(9):
                x_=-.78+i*.135;skewer(x_,y+.155,.72,.42,0,-pi/2);[blob(.030,PRD([0xa85a24,0xc07430,0x8a4418][(i+j)%3],.25),x_,y+.165,.62-j*.062,(1,.8,1.05),i+j*7,.2,7,4) for j in range(5)]
        elif k==5:
            bx(-1.0,.5,y,y+.09,.20,.64,IRON,.008);[(loft([(.155,.085,.042,0),(.165,.095,.047,.035),(.13,.07,.035,.05)],PRD(0xe0a448,.6),-.88+(i%6)*.205,y+.085,.29+(i//6)*.13,4),blob(.026,PRD(0xf6b020,.2),-.88+(i%6)*.205,y+.132,.29+(i//6)*.13,(1.3,.5,1),i,.08,7,4)) for i in range(18)]
        elif k==6:
            loft([(1.4,.52,.03,0),(1.44,.56,.03,.16),(1.38,.50,.03,.16),(1.36,.48,.03,.03)],SS,-.3,y,.42,3);bx(-.98,.38,y+.10,y+.115,.18,.66,M('flat',0xc89a54,.05),0)
            for i in range(24):x_=-.92+(i%12)*.112;z_=.30+(i//12)*.24;skewer(x_,y+.06,z_,.26,0,.25);blob(.034,PRD([0xe4c88c,0xd8b470][i%2],.4),x_,y+.13,z_+.02,(.9,1.0,.6),i,.12,6,4)
        else:
            bx(-1.0,.5,y,y+.10,.24,.64,M('flat',0xe6f2f6,.25),.01)
            for i in range(14):
                x_=-.90+(i%7)*.21;z_=.34+(i//7)*.18;lathe([(0,.002),(.030,0),(.036,.05)],PRD(0xd82a44,.2),x_,y+.09,z_,10);lathe([(.036,.05),(.041,.12),(0,.121)],PRD(0xf8c4cc,.25),x_,y+.09,z_,10);lathe([(.0325,0),(.044,.135),(.045,.137),(0,.138)],GLM,x_,y+.089,z_,10);cyl(.004,.004,.12,PRD(0xe84a8a,.4),x_+.01,y+.27,z_,5,0,r=(.12,0,.1))
        # gas bottle, boxes and a stool behind
        cyl(.14,.14,.46,M('flat',0x8a8f92,.5,.4),-.95,.24,-.45,14,.03);[box(.38,.26,.30,CARD,.85,.13+i*.27,-.42,.004) for i in(0,1)];lathe([(0,.44),(.15,.44),(.16,.42),(.13,.0),(.12,0),(.14,.40),(0,.41)],M('flat',0xc8281c,.4),.15,0,-.35,12)
SX=[-17.0,-11.6,-6.2,-.8,4.6,10.0,15.4,20.8];SC_=[(0xf0b020,0xfff4e0),(0xd8301c,0xfff0e0),(0xe83a5a,0xffe4ea),(0xf08a20,0xfff4d8),(0x2f5a8a,0xf0f4f8),(0xf0c040,0xfffaf0),(0x2a6a9a,0xe8f2fa),(0xe860a0,0xfff0f8)]
with grp(0):
    for k in range(8):stall(k,SX[k],1 if k%2 else -1,*SC_[k])
# ================================================================ daylight
area((0,16.5,0),58,9.4,6200,(.86,.94,1),(0,-1,0),1);area((2,17,9),56,4,5200,(1,.95,.84),(0,-1,-.62),1,.5)
OB=[(HX0-.3,HX1+.1,-HZ-.2,HZ+.2),(-23.6,-22.2,-2.35,-1.85)]+[(x-1.3,x+1.3,-1.02,1.02) for x in SX]+[(x-.2,x+.2,s*3.15-.2,s*3.15+.2) for x,s in((-16.2,1),(-8.6,-1),(-.4,1),(8.2,-1),(14.6,1),(22.8,-1))]+[(gx-.25,gx+.25,q*3.95-.25,q*3.95+.25) for q in(-1,1)]
STAND=dict(rect=(-23.5,25.3,-4.2,4.2),obst=OB,extra=[(-25.5,2.6),(-25.5,-2.6)]);PROBE=(-3.4,1.9,2.4);BOUNDS=(-29.5,0,-Z,29.5,13,Z)
VIEWS={'a':((-22.8,1.6,2.6),(0,2.2,.6)),'b':((-9.0,1.6,2.8),(6,2.2,.4)),'c':((1.8,1.6,-2.6),(-9,2.2,-1.2)),'d':((16,1.6,2.8),(29,2.4,-.6)),'e':((-3.6,1.6,2.6),(-.6,1.1,.3)),'f':((8,1.6,-3.0),(3,1.3,4.6)),'g':((-14,1.6,-2.8),(-29,2.4,.6)),'h':((21,1.6,-2.6),(9,2.2,2))}
