# ================================================================ fountain, gate, college on the top, parapet, roofs beyond, things in the streets
OBS=[]   # x0 x1 z0 z1 the game keeps feet out of
def ob(x,z,r):OBS.append((round(x-r,2),round(x+r,2),round(z-r,2),round(z+r,2)))
C0=[(LineString(r.coords)) for r in [U_.exterior]+list(U_.interiors)]
def wallpt(x,z,off=.35):   # nearest place at the foot of a wall: position and the way it faces
    C=min(C0,key=lambda c:c.distance(Point(x,z)));p=C.interpolate(C.project(Point(x,z)));n=np.array([x-p.x,z-p.y]);n/=np.linalg.norm(n)+1e-9;return p.x+n[0]*off,p.y+n[1]*off,math.atan2(n[0],n[1])
def free(x,z,r=1.0):return all(math.hypot(x-q[0],z-q[2])>r for q in DOORS)
WAT=M('flat',0x141c22,.03)
with grp(0):
    # ---- fountain: an eight-sided basin, a stone column with four mouths and the oldest lamp of the town on top
    FX,FZ,FY=.5,-5.0,6.0;lathe([(1.62,-.2),(1.62,.10),(1.50,.12),(1.50,.16),(1.42,.20),(1.38,.50),(1.50,.56),(1.50,.64),(1.20,.66),(1.17,.30)],M('conc',0x6c6961,.6),FX,FY,FZ,8,(0,pi/8,0),ang=20);cyl(1.19,1.19,.02,WAT,FX,FY+.50,FZ,8,0,(0,pi/8,0))
    lathe([(.42,.3),(.42,.72),(.34,.78),(.26,.84),(.25,1.30),(.40,1.42),(.62,1.50),(.66,1.58),(.60,1.60),(.30,1.55),(.20,1.62),(.17,2.1),(.24,2.2),(.24,2.28),(.12,2.34)],M('conc',0x767268,.6),FX,FY,FZ,12);cyl(.58,.58,.01,WAT,FX,FY+1.575,FZ,14,0)
    for k in range(4):a=k*pi/2+pi/4;s_,c_=math.sin(a),math.cos(a);tube([(FX+s_*.20,FY+1.12,FZ+c_*.20),(FX+s_*.42,FY+1.14,FZ+c_*.42),(FX+s_*.52,FY+1.06,FZ+c_*.52)],[.05,.03],BSS,8,3);tube([(FX+s_*.52,FY+1.05,FZ+c_*.52),(FX+s_*.64,FY+.86,FZ+c_*.64),(FX+s_*.70,FY+.50,FZ+c_*.70)],[.012,.016],GLM,6,4);blob(.09,M('conc',0x767268,.7),FX+s_*.27,FY+1.14,FZ+c_*.27,(1,1.2,1),k)
    lathe([(.06,2.3),(.05,3.0),(.10,3.06),(.04,3.12)],IRO,FX,FY,FZ,10);[tube([(FX,FY+2.9,FZ),(FX+q*.35,FY+3.1,FZ),(FX+q*.62,FY+2.98,FZ)],.018,IRO,6,4) for q in(-1,1)];[lbody(FX+q*.62,FY+2.70,FZ,1.1) for q in(-1,1)];lbody(FX,FY+3.42,FZ,1.7);L_point((FX,FY+3.42,FZ),.09,120,(1,.60,.27));[(L_point((FX+q*.62,FY+2.70,FZ),.05,34,(1,.60,.27)),LAN.append((FX+q*.62,FY+2.70,FZ,1.1))) for q in(-1,1)];LAN.append((FX,FY+3.42,FZ,1.7));ob(FX,FZ,1.52)
    # benches round it
    for a in(.7,2.5,-2.3):
        x,z=FX+math.sin(a)*3.95,FZ+math.cos(a)*3.95;y=g_(x,z)
        if not free(x,z,1.2):continue
        with at(x,y,z,a+pi):
            [box(1.5,.035,.085,DOK,0,.44,-.14+i*.10,.008) for i in range(4)];[box(1.5,.09,.03,DOK,0,.60+i*.13,-.24-i*.03,.008) for i in range(3)];[(tube([(q*.62,0,.20),(q*.62,.42,.20),(q*.62,.46,-.18),(q*.62,.92,-.32)],.022,IRO,7,4),tube([(q*.62,.46,-.16),(q*.62,0,-.24)],.022,IRO,7,1),tube([(q*.62,.44,.2),(q*.62,.64,.16),(q*.62,.66,-.24)],.018,IRO,7,4)) for q in(-1,1)]
        ob(x,z,.55)
    # ---- lamps standing in the streets
    for x,z,e in((2.55,28.6,85),(-2.55,23.6,80),(-3.9,-9.3,80),(4.9,-2.0,80),(12.0,16.3,70),(10.9,-11.6,75),(11.7,-24.2,75),(2.2,-29.4,75),(-6.6,-30.6,85),(-13.9,-27.9,85),(-14.9,5.6,60),(20.9,-22.9,75),(28.4,-20.2,75),(-10.6,7.2,75),(-4.6,1.4,60)):
        x,z,_=wallpt(x,z,.34)
        if U_.contains(Point(x,z)):lamppost(x,z,g_(x,z)-.02,e);ob(x,z,.2)
    # ---- the south gate
    GYz=33.7
    with at(0,0,GYz,pi):
        gm=M('rubb',0x5a5852,.85);A=(-1.55,1.55,-.5,3.6);wall(-4.2,4.2,-1,6.6,[A],gm);arch_fill(0,-.5,3.1,4.1,gm,.9,TRM);reveal(-1.55,1.55,-.5,1.0,.9,TRM,0);b0(-1.6,1.6,-.5,3.7,-1.0,-.9,DARK)
        for q in(-1,1):
            [box(1.42/3-.012,3.4,.10,DOK,q*(.06+1.42*(i+.5)/3),1.65,-.80,.01,'y') for i in range(3)];[box(1.42,.09,.02,IRO,q*.77,y,-.74,.004) for y in(.5,1.6,2.7)];[blob(.022,IRR,q*(.16+i*.21),y,-.725,am=0,nu=6,nv=4) for i in range(7) for y in(.5,1.6,2.7)];tube([(q*.18+math.sin(t)*.08,1.25+math.cos(t)*.08,-.70) for t in np.linspace(0,6.283,13)],.012,BSS,6,1,False)
        for i in range(8):box(.62,.75,.62,gm,-3.7+i*1.057,6.95,-.32,.02);box(.72,.08,.72,TRMd,-3.7+i*1.057,7.36,-.32,.02)
        box(8.6,.16,.9,TRMd,0,6.58,-.32,.03);pic('p_rb',1.3,0,2.7,3.3,.02) ;lantern_w(-2.15,2.75,.42,1.35,60);lantern_w(2.15,2.75,.42,1.35,60);box(1.1,1.1,.10,TRM,0,4.75,.03,.03);disc('ckT',.46,0,4.75,.085,.3,(0,.25));lancet(-2.9,4.0,.45,1.5,gm,0) if 0 else None
        for q in(-1,1):lathe([(1.35,-1),(1.35,0),(1.22,.3),(1.20,7.4),(1.34,7.55),(1.36,7.75),(1.2,7.8)],gm,q*4.4,0,-.5,16);lathe([(1.55,7.7),(.8,9.4),(.3,10.9),(.02,11.7)],SLT2,q*4.4,0,-.5,16,ang=50);finial(q*4.4,11.6,-.5,1.3);[(glassp(q*4.4+math.sin(a)*1.20,y,-.5+math.cos(a)*1.20,.26,.9,.9,a)) for a,y in((q*-.5,2.8),(q*-.15,5.6))]
    pic('e_po',.9,0,-3.1,2.0,GYz-.03,pi,rough=.6)
    # ---- the arch at the end of the lane: the way to the football ground
    ax_,az_=31.35,-17.35;ar_=math.atan2(-.88,-.47)
    with at(ax_,0,az_,ar_):
        y=9.6;am=M('ashl',0x57575a,.85);wall(-3.1,3.1,y-1,y+4.8,[(-1.2,1.2,y-.4,y+2.95)],am);arch_fill(0,y-.4,2.4,3.35,am,1.2,TRM);reveal(-1.2,1.2,y-.4,y+.80,1.2,TRM,0);b0(-1.25,1.25,y-.4,y+3.05,-1.3,-1.2,DARK);[tube([(i*.2,y-.1,-1.0),(i*.2,y+2.9,-1.0)],.014,IRO,6,1,False) for i in range(-5,6)];[b0(-1.2,1.2,y+h,y+h+.04,-1.02,-.98,IRO) for h in(.25,1.25,2.2)];box(6.4,.2,.7,TRMd,0,y+4.85,-.2,.03);[lathe([(.24,0),(.24,.10),(.14,.16),(.20,.32),(.12,.50),(0,.56)],TRMd,q*2.7,y+4.95,-.2,12) for q in(-1,1)]
        pic('p_st',1.7,0,0,y+3.55,.03);lantern_w(-1.75,y+2.35,.4,1.25,55);lantern_w(1.75,y+2.35,.4,1.25,55);pic('po0',.55,0,-2.2,y+1.55,.012);pic('f_cr',.42,0,2.2,y+1.6,.012)
    # ---- the pend: a house built over Cat's Close
    with at(4.5,0,18.85,math.atan2(-5.7,1.4)):
        y=1.72;pm=M('rubb',0x66625a,.85)
        for zz,sg in((1.0,1),(-1.0,-1)):
            with at(0,0,zz,0 if sg>0 else pi):
                wall(-1.7,1.7,y-1,y+5.2,[(-1.02,1.02,y-1,y+2.75),(-.40,.40,y+3.55,y+4.65)],pm);arch_fill(0,y-1,2.04,3.75,pm,1.0,TRM);reveal(-1.02,1.02,y-1,y+.95,1.0,TRM,0);sash(0,y+3.55,.8,1.1,M('wood',0xa89c84,.5),.9,3,2);tri([(-1.7,y+5.2,0),(1.7,y+5.2,0),(0,y+7.0,0)],pm)
        roofq((1.85,y+5.05,1.15),(1.85,y+5.05,-1.15),(0,y+7.05,1.15),(0,y+7.05,-1.15),SLT,.03);roofq((-1.85,y+5.05,-1.15),(-1.85,y+5.05,1.15),(0,y+7.05,-1.15),(0,y+7.05,1.15),SLT,.03);tube([(0,y+7.08,1.15),(0,y+7.08,-1.15)],.07,RDG,6,1);tube([(0,y+2.75,0),(0,y+2.45,0)],.008,IRO,4,1);lbody(0,y+2.25,0,1.0);L_point((0,y+2.2,0),.05,26,(1,.60,.27));LAN.append(world((0,y+2.25,0))+(1.,))
    # ---- the old college closes the top of the hill
    cm=M('ashl',0x64635f,.85)
    with at(-8.4,0,-31.75,0):
        y=13.2;w=10.6;L_=[(-3.75,1.0),(-1.95,1.0),(1.95,1.0),(3.75,1.0)];ops=[(x-.5,x+.5,y+1.6,y+6.0) for x,_ in L_]+[(-.95,.95,y-.2,y+3.3)];wall(-w/2,w/2,y-1,y+8.2,ops,cm);[lancet(x,y+1.6,1.0,4.4,cm,1.2) for x,_ in L_]
        arch_fill(0,y-.2,1.9,3.5,cm,.7,TRM);reveal(-.95,.95,y-.2,y+1.6,.7,TRM,0);[box(.92/3-.01,3.3,.09,DOK,q*(.02+.92*(i+.5)/3),y+1.5,-.62,.008,'y') for q in(-1,1) for i in range(3)];[box(.80,.07,.02,IRO,q*.47,y+h,-.565,.004) for q in(-1,1) for h in(.5,1.7)];[tube([(p,q_,.03+.05*k) for p,q_ in pointed(0,y-.2,2.15+k*.24,3.65+k*.16)],.07,TRM,6,1) for k in range(2)];[box(2.6+.6*k,.16,.45+.35*k,TRMd,0,y+.10-.16*k,.12+.17*k,.015) for k in range(2)]
        for x in(-5.1,-2.85,-1.25,1.25,2.85,5.1):   # buttresses with pinnacles
            [box(.46-.04*k,h1-h0,.75-.18*k,cm,x,y+(h0+h1)/2,.32-.08*k,.02) for k,(h0,h1) in enumerate(((-1,2.6),(2.6,5.4),(5.4,7.6)))];[box(.56,.10,.82-.18*k,TRMd,x,y+h,.32-.08*k,.02) for k,h in enumerate((2.6,5.4))];lathe([(.26,7.6),(.26,8.6),(.33,8.7),(.20,8.8),(.03,10.4),(0,10.45)],TRM,x,y,.16,4,(0,pi/4,0),ang=20)
        for i in range(12):box(.52,.62,.36,cm,-4.95+i*.9,y+8.5,-.16,.015);
        box(w+.1,.14,.5,TRMd,0,y+8.18,-.12,.02);roofq((-w/2,y+8.3,-.5),(w/2,y+8.3,-.5),(-w/2,y+12.4,-4.2),(w/2,y+12.4,-4.2),SLT,.03,8);wallZ(-7,0,y-1,y+8.2,-w/2,-1,cm);wallZ(-7,0,y-1,y+8.2,w/2,1,cm)
        with at(-3.1,0,-2.4):   # the clock tower, seen from everywhere
            tm=M('ashl',0x5c5b58,.85);[wall(-1.8,1.8,y+7,y+19,[],tm,z,s_) for z,s_ in((1.8,1),(-1.8,-1))];wallZ(-1.8,1.8,y+7,y+19,-1.8,-1,tm);wallZ(-1.8,1.8,y+7,y+19,1.8,1,tm)
            for a in(0,pi/2,-pi/2,pi):
                with at(0,0,0,a):
                    lathe([(.98,-.06),(1.10,-.02),(1.10,.05),(.98,.08)],TRM,0,y+13.3,1.82,28,(pi/2,0,0));disc('ckT',.99,0,y+13.3,1.835,.3,(0,1.3));[ (box(.62,2.5,.06,TRM,x,y+16.9,1.82,.01),box(.42,2.2,.03,DARK,x,y+16.85,1.845,0),[box(.46,.05,.08,cm,x,y+15.9+i*.27,1.86,0) for i in range(8)]) for x in(-.55,.55)];box(3.9,.16,.2,TRMd,0,y+15.2,1.86,.02);box(3.9,.2,.26,TRMd,0,y+18.95,1.86,.02);[box(.5,.6,.24,cm,-1.55+i*.775,y+19.35,1.76,.02) for i in range(5)]
            [lathe([(.42,18.9),(.42,20.6),(.52,20.7),(.30,20.9),(.03,23.2)],TRM,q*1.75,y,r*1.75,8,ang=20) for q in(-1,1) for r in(-1,1)];lathe([(1.75,19.2),(1.45,20.4),(.85,24.4),(.3,28.4),(.04,31.0)],SLT2,0,y,0,8,(0,pi/8,0),ang=20);finial(0,y+30.8,0,2.2);L_point((0,y+13.3,2.6),.3,30,(1,.75,.45))
        lantern_w(-1.55,y+2.6,.42,1.25,60);lantern_w(1.55,y+2.6,.42,1.25,60);area((0,y+4,.7),8,2,30,(1,.66,.4),(0,-.4,1))
    # ---- parapet of the overlook, with a drop behind it
    PP=[];[PP.append([p]) if not PP or math.hypot(p[0]-PP[-1][-1][0],p[1]-PP[-1][-1][1])>.7 else PP[-1].append(p) for p in PAR]
    for G in PP:
        if len(G)<3:continue
        ls=LineString(G);n=max(2,int(ls.length/.8));Q=[np.array(ls.interpolate(i/n,normalized=True).coords[0]) for i in range(n+1)]
        for a,b in zip(Q[:-1],Q[1:]):
            c=(a+b)/2;t=(b-a)/np.linalg.norm(b-a);n_=np.array([-t[1],t[0]]);n_=n_ if U_.contains(Point(c+n_*.4)) else -n_;W=np.linalg.norm(b-a)
            with at(c[0],0,c[1],math.atan2(n_[0],n_[1])):wall(-W/2-.02,W/2+.02,12.4,14.12,[],M('rubb',0x66645c,.85));wall(-W/2-.02,W/2+.02,8.0,14.12,[],M('rubb',0x5a5852,.85),-.40,-1);box(W+.05,.13,.58,TRM,0,14.18,-.20,.02)
        for i in range(0,n+1,4):p=Q[i];box(.52,1.35,.52,TRMd,p[0],13.85,p[1],.02);blob(.21,TRM,p[0],14.75,p[1],am=0,nu=12,nv=8)
    # ---- things people left in the streets
    CE_=unary_union(FOOT);k=0
    for x,z,kind in((-2.3,21.6,'b'),(2.1,23.8,'c'),(-2.6,27.6,'p'),(2.7,30.4,'c'),(-5.4,13.2,'b'),(-9.9,9.4,'p'),(-11.0,3.2,'c'),(-8.6,-1.4,'p'),(-4.8,-5.0,'b'),(5.6,-7.6,'c'),(6.6,-10.9,'p'),(11.6,-13.8,'c'),(14.9,-17.2,'b'),(12.0,-26.4,'p'),(6.8,-29.6,'b'),(1.4,-26.9,'c'),(8.6,17.1,'b'),(9.3,12.6,'c'),(12.8,13.0,'p'),(5.7,17.7,'c'),(9.8,1.4,'b'),(8.0,-1.6,'p'),(6.2,-3.2,'c'),(-13.8,-12.4,'b'),(-11.4,-12.3,'p'),(-14.7,-18.8,'c'),(-16.6,5.0,'b'),(-15.9,3.2,'p'),(-13.9,6.1,'c'),(17.0,-23.2,'b'),(22.2,-20.0,'c'),(26.5,-21.6,'p'),(-14.9,-26.2,'c'),(-3.6,-26.8,'p'),(2.0,17.6,'p'),(-3.6,8.4,'p'),(3.7,-9.2,'p')):
        x0,z0,ry=wallpt(x,z,.40)
        if not U_.contains(Point(x0,z0)) or not free(x0,z0,1.15):continue
        y=g_(x0,z0);s_,c_=W2(ry);k+=1;tx,tz=c_,-s_
        if kind=='b':
            barrel(x0,y-.03,z0,1.05,0,k);q=(x0+tx*.62,z0+tz*.62)
            if free(*q):barrel(q[0],g_(*q)-.03,q[1],.92,0,k*2);ob(*q,.3)
            k%2 and barrel(x0+tx*.3+s_*.05,y+.84,z0+tz*.3+c_*.05,.85,1,ry+pi/2);ob(x0,z0,.33)
        elif kind=='c':
            crate_(x0,y-.02,z0,.56,.34,.42,ry+.1,[None,0x9a2a1c,0xb8842a,0x5a7a2a][k%4]);crate_(x0+tx*.10,y+.32,z0+tz*.10,.50,.30,.38,ry-.25,[0x9a2a1c,None,0x7a5a30][k%3]);q=(x0-tx*.66,z0-tz*.66)
            if free(*q):crate_(q[0],g_(*q)-.02,q[1],.48,.32,.40,ry+.3);ob(*q,.28)
            ob(x0,z0,.32)
        else:
            for j in range(3):
                q=(x0+tx*(j-1)*.46,z0+tz*(j-1)*.46);h=[.34,.46,.28][(j+k)%3];y_=g_(*q)
                if not free(*q,.8):continue
                lathe([(.0,0),(h*.36,0),(h*.50,h*.92),(h*.56,h*.93),(h*.56,h),(h*.46,h),(h*.44,h*.86),(0,h*.84)],[POTm,TRMd,POT2][(j+k)%3],q[0],y_-.02,q[1],14);leaves((q[0],y_+h+.16,q[1]),90,.34,.40,.34,.028,.06,dn=0);j%2==0 and leaves((q[0],y_+h+.24,q[1]),30,.36,.34,.36,.02,.034,[FLs[(k+j)%5]])
            ob(x0,z0,.30)
    # tables in front of the tea room
    cxx,czz,cry=CF['front'];s_,c_=W2(cry)
    for u,v in((.55,1.35),(2.0,1.25)):
        x,z=cxx+c_*u+s_*v,czz-s_*u+c_*v;y=g_(x,z);ctable(x,y,z,.31);ob(x,z,.36)
        for a in(cry+pi/2-.3,cry-pi/2+.3):X,Z=x+math.sin(a)*.56,z+math.cos(a)*.56;chair_(X,g_(X,Z),Z,a+pi,0x2a1c12);ob(X,Z,.2)
    # the finger post at the bottom of the hill, and one in the square
    for x,z,A in((2.35,21.8,(('p_rb',2.95),('p_cc',1.2))),(5.3,-5.6,(('p_st',.65),('p_vp',2.2),('p_cc',-.1)))):
        y=g_(x,z);lathe([(.10,0),(.10,.2),(.05,.26),(.045,2.75),(.08,2.8),(0,2.95)],IRO,x,y,z,10);ob(x,z,.16)
        for i,(n_,a) in enumerate(A):
            w=1.05 if n_=='p_st' else .95
            with at(x,y+2.5-i*.29,z,a):box(w+.05,w/PR[n_][4]+.03,.03,IRO,w/2+.06,0,0,.004);pic(n_,w,0,w/2+.06,0,.0165);pic(n_,w,0,w/2+.06,0,-.0165,pi)
    # street names on the houses, notices, a letter box
    def onwall(n_,w,x,z,h):
        L=[(abs(math.hypot(q[0]-x,q[1]-z)),q) for q in PLT];_,q=min(L);D_,S,ye=PLT[q];s_,c_=W2(D_['ry']);u=(x-D_['c'][0])*c_-(z-D_['c'][1])*s_;u=max(-D_['w']/2+w/2+.1,min(D_['w']/2-w/2-.1,u));X,Z=D_['c'][0]+c_*u,D_['c'][1]-s_*u;pic(n_,w,0,X+s_*.045,g_(X,Z)+h,Z+c_*.045,D_['ry'],rough=.4)
    for a in(('p_rb',1.0,2.6,22.5,2.95),('p_fs',1.0,5.2,-8.3,2.9),('p_cc',1.0,2.4,18.0,2.7),('p_ms',1.0,-5.4,-7.6,2.7),('p_lw',1.0,15.3,-22.6,2.8),('p_vp',1.0,-2.5,-30.6,2.8),('po1',.36,-1.9,18.6,1.6),('po2',.40,-7.6,-2.0,1.65),('po0',.42,11.4,-12.0,1.65),('po0',.42,2.4,26.5,1.6),('po1',.36,12.0,-19.0,1.6)):onwall(*a)
    x,z,ry=wallpt(-2.4,25.4,.34);y=g_(x,z)
    if free(x,z,.9):lathe([(.24,0),(.24,.12),(.21,.16),(.21,1.30),(.25,1.34),(.25,1.42),(.12,1.52),(0,1.55)],M('flat',0x6a1612,.35),x,y-.03,z,18);box(.24,.03,.02,DARK,x+math.sin(ry)*.21,y+1.16,z+math.cos(ry)*.21,.002,r=(0,ry,0));ob(x,z,.26)
    # washing and little flags across the closes
    for (x0,y0,z0),(x1,y1,z1) in(((9.6,8.6,6.6),(12.2,8.9,7.2)),((-15.0,10.4,-1.9),(-13.2,10.6,-2.4)),((-2.3,7.4,23.0),(2.4,7.6,21.6)),((10.8,13.6,-14.6),(15.0,13.8,-13.6))):
        P=[(x0+(x1-x0)*t,y0+(y1-y0)*t-.35*math.sin(pi*t),z0+(z1-z0)*t) for t in np.linspace(0,1,9)];tube(P,.006,DARK,4,1,False);ry=-math.atan2(z1-z0,x1-x0)
        for i in range(1,8):p=P[i];cl=[0x8a2a20,0xc8922a,0x2a4a3a,0xd8ccb0,0x2a3a5a][i%5];h=.22 if z0>20 or z0<-10 else rr.uniform(.4,.7);w=.24 if h<.3 else .34;V_=[(-w/2,0,0),(w/2,0,0),(0,-h,.02)] if h<.3 else [(-w/2,0,0),(w/2,0,0),(w/2*.96,-h,.05),(-w/2*.96,-h,.03)];
        for i in range(1,8):
            p=P[i];cl=[0x8a2a20,0xc8922a,0x2a4a3a,0xd8ccb0,0x2a3a5a][i%5];fl_=z0>20 or z0<-10;h=.24 if fl_ else rr.uniform(.4,.7);w=.22 if fl_ else .26
            with at(*p,ry):m_=M('clot',cl,.9);V_=[(-w/2,0,0),(w/2,0,0),(0,-h,.02),(0,-h,.02)] if fl_ else [(-w/2,0,0),(w/2,0,0),(w/2*.96,-h,.05),(-w/2*.96,-h,.03)];quad(V_,m_);quad(V_[::-1],m_)
    # ---- roofs beyond roofs: only what shows above the streets
    G_=unary_union([U_.buffer(4.0),unary_union(FOOT).buffer(.3)]);nf=0;placed=[]
    for ring_,(o0,o1) in enumerate(((5.0,9),(10,15),(17,23))):
        C=LineString(U_.buffer(o0+3).exterior.coords);n=int(C.length/(5.6+ring_*1.5))
        for i in range(n):
            p=C.interpolate((i+rr.uniform(-.2,.2))/n,normalized=True);x,z=p.x,p.y;w,d=rr.uniform(4.2,6.4),rr.uniform(5,8);ry=rr.choice([0,pi/2])+rr.uniform(-.3,.3);Q=Point(x,z).buffer(max(w,d)*.55)
            if G_.intersects(Point(x,z).buffer(min(w,d)*.45)) or any(math.hypot(x-a,z-b)<4.4 for a,b in placed) or abs(x)>38 or z<-39 or z>39 or (z>34 and abs(x)<7):continue
            placed.append((x,z));y=gy(x,z,OUTS)-rr.uniform(0,1.5);h=rr.uniform(6,10.5)-ring_*1.0;mt=STN[rr.randrange(12)];m=M(mt[0],mt[1],.85);nf+=1
            with at(x,0,z,ry):
                [wall(-w/2,w/2,y-3,y+h,[],m,q*d/2,q) for q in(-1,1)];[wallZ(-d/2,d/2,y-3,y+h,q*w/2,q,m) for q in(-1,1)];hr=w/2*rr.uniform(1.,1.4);[tri([(-q*w/2,y+h,q*d/2),(q*w/2,y+h,q*d/2),(0,y+h+hr,q*d/2)],m) for q in(-1,1)]
                roofq((w/2+.2,y+h-.2,d/2+.15),(w/2+.2,y+h-.2,-d/2-.15),(0,y+h+hr+.04,d/2+.15),(0,y+h+hr+.04,-d/2-.15),SLT,.05,3,1);roofq((-w/2-.2,y+h-.2,-d/2-.15),(-w/2-.2,y+h-.2,d/2+.15),(0,y+h+hr+.04,-d/2-.15),(0,y+h+hr+.04,d/2+.15),SLT,.05,3,1);chimney(rr.choice([-1,1])*.5,y+h+hr*.4,y+h+hr+.9,rr.uniform(-.3,.3)*d,.9,.5,m,3,rr.random()<.5)
                for q in(-1,1):
                    for c in(-.27,.27):
                        for f in range(2):yy=y+h-1.3-f*2.6;box(.98,1.5,.05,TRM,c*w,yy,q*d/2,.0);glassp(c*w,yy,.8,1.3,q*(d/2+.03),litw(),0 if q>0 else pi)
                        with at(0,0,0,pi/2):box(.98,1.5,.05,TRM,c*d,y+h-1.4,q*w/2,.0);glassp(c*d,y+h-1.4,.8,1.3,q*(w/2+.03),litw(),0 if q>0 else pi)
print('beyond',nf,'lamps',len(LAN),'smoke',len(SMK),'obst',len(OBS))
# ================================================================ sky
area((-3,42,0),110,110,3600,(.42,.55,.92),(0,-1,0),0)
area((-2,46,0),130,130,66000,(.80,.90,1.0),(0,-1,0),1);area((-34,40,34),50,40,22000,(1,.90,.76),(.60,-.62,-.55),1,.7)
_p=[]
for x in np.arange(-19,34,1.5):
    for z in np.arange(-33.5,34,1.5):
        X,Z=x+rr.uniform(-.3,.3),z+rr.uniform(-.3,.3)
        if depth(X,Z)>.22 and not any(a<X<b and c<Z<d for a,b,c,d in OBS):_p.append((round(X,2),round(gy(X,Z),2),round(Z,2)))
for q in OUTS:
    for t in(0,.33,.66):x,z=q[1]+(q[5]-q[1])*t,q[2]+(q[6]-q[2])*t;_p.append((x,gy(x,z),z))
STAND=dict(rect=(-18,33,-32,33),obst=OBS,extra=[],pts=_p);PROBE=(1,9.5,-3);BOUNDS=(-39,-1,-40,39,46,40)
OUT_=dict(lan=[[round(v,2) for v in q] for q in LAN],smk=[[round(v,2) for v in q] for q in SMK])
json.dump(dict(net=[[q[0]]+[round(v,3) for v in q[1:]] for q in NET],obs=OBS,lan=OUT_['lan'],smk=OUT_['smk'],shops={k:dict(f=v['front'],y=v['y'],hw=v['hw'],hd=v['hd'],dx=v['dx']) for k,v in SHOPS.items()}),open(D+'ednet.json','w'))
def vw(x,z,tx,ty,tz,h=1.62):return((x,g_(x,z)+h,z),(tx,ty,tz))
VIEWS=dict(a=vw(0,30.5,-1.0,6.5,14),b=vw(.6,21.5,-2.4,4.8,10),c=vw(-5.9,12.6,-2.6,4.6,10),d=vw(-8.6,5.0,-4.0,8.6,-6),e=vw(-3.2,-.8,3.0,8.0,-9),f=vw(4.6,-1.6,-3.2,9.6,-10),g=vw(9.2,-24.2,6.2,12.2,-19.6),h=vw(-9.5,-26.4,2,8,4),i=vw(-4.5,-26.6,-10,20,-33),j=vw(10.7,16.2,13.4,3.9,14.3),k=vw(10.6,4.4,10.9,3.2,14),l=vw(13.2,-19.4,5,13.4,-25.5))
def ins(S,u,v,tu,tv,ty=1.3):
    cx,cz,ry=S['front'];s,c=W2(ry);f=lambda u,v:(cx+c*u+s*v,cz-s*u+c*v);a=f(u,v);b=f(tu,tv);return((a[0],S['y']+1.6,a[1]),(b[0],S['y']+ty,b[1]))
VIEWS.update(m=ins(BK,-1.7,-.9,1.1,-4.9),n=ins(AN,1.3,-.8,-.9,-4.4),o=ins(CF,-1.6,-.9,1.2,-3.6),p=ins(BK,1.6,-4.9,-1.0,-.4,1.1))
