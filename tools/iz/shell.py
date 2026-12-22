from mats import *
HD=2.72;HK=2.62
# ============================================================ dining room shell
with grp('D'):
    flat(-7,7,-10.4,-3.45,0,1,STO);flat(2.76,3.7,-3.45,-3.3,0,1,STO)
    # ceiling: dark boards between the beams, each a little different
    n=0
    for i in range(35):
        x0=-7+i*.4;c=[0x3d2c20,0x36271d,0x443020,0x3a2a20][i*7%4];flat(x0,x0+.396,-10.4,-3.45,HD+(.0 if i%2 else .004),-1,M('wood',c,.6))
    flat(-7,7,-10.4,-3.45,HD+.03,-1,M('flat',0x080605,.9))
    for z in(-9.6,-8.35,-7.1,-5.85,-4.6):box(14,.15,.12,DK2,0,HD-.07,z,.008,'x')
    for x in(-2.36,2.36):box(.17,.19,6.95,DK2,x,HD-.1,-6.93,.01,'z')
    # walls: board dado, plaster above, posts and a rail
    def wall(ax,c,a0,a1,s,posts,ops=()):
        cur=a0
        for o0,o1,oh in sorted(ops)+[(a1,a1,0)]:
            if o0-cur>.01:(wallX if ax=='x' else wallZ)(cur,o0,.0,HD,c,s,PL)
            if o1>o0:(wallX if ax=='x' else wallZ)(o0,o1,oh,HD,c,s,PL)
            cur=o1
        def free(a,b):return not any(a<o1-.001 and b>o0+.001 for o0,o1,_ in ops)
        n=int(round((a1-a0)/.13));w=(a1-a0)/n;k=0
        while k<n:
            a=a0+k*w
            if free(a,a+w):
                m=M('wood',[0x4a3120,0x432b1c,0x523623,0x3f281a][(k*5+k//3)%4],.45)
                p=(a+w/2,.45,c+s*.009) if ax=='x' else (c+s*.009,.45,a+w/2);box(*( (w-.003,.86,.018) if ax=='x' else (.018,.86,w-.003)),m,*p,.004,'y')
            k+=1
        segs=[];cur=a0
        for o0,o1,_ in sorted(ops)+[(a1,a1,0)]:
            if o0-cur>.03:segs.append((cur,o0))
            cur=o1
        for a,b in segs:
            for y,h,t in((.905,.05,.034),(.05,.1,.026)):q=((a+b)/2,y,c+s*t/2);box(*((b-a,h,t) if ax=='x' else (t,h,b-a)),DK2,*(q if ax=='x' else (q[2],y,q[0])),.005,ax)
            q=c+s*.012;box(*((b-a,.06,.024) if ax=='x' else (.024,.06,b-a)),DK2,*(((a+b)/2,2.2,q) if ax=='x' else (q,2.2,(a+b)/2)),.004,ax) if posts!=0 else None
        for p in posts or ():box(*((.105,HD,.05) if ax=='x' else (.05,HD,.105)),DK2,*((p,HD/2,c+s*.02) if ax=='x' else (c+s*.02,HD/2,p)),.008,'y')
    wall('x',-10.4,-7,7,1,(-6.94,-4.6,-2.36,-.55,1.1,2.95,4.8,6.94))
    wall('x',-3.45,-7,-3.7,-1,(-6.94,-3.77));wall('x',-3.45,3.7,7,-1,(3.77,6.94))
    wall('z',-7,-10.4,-3.45,1,(-10.33,-6.62,-3.52),[(-5.4,-4.4,2.12)])
    wall('z',7,-10.4,-3.45,-1,(-10.33,-7.4,-3.52),[(-6.32,-5.48,2.05),(-9.32,-8.48,2.05)])
    # door frames through the wall
    for z in(-5.9,-8.9):
        for s in(-1,1):box(.13,2.1,.05,DK2,7.0,1.05,z+s*.435,.004);box(.028,2.14,.07,DK2,6.925,1.07,z+s*.487,.006)
        box(.13,.05,.92,DK2,7.0,2.073,z,.004);box(.028,.075,1.05,DK2,6.925,2.12,z,.006);box(.13,.012,.84,DK2,7.0,.006,z,.003);[box(.022,2.05,.04,DK2,6.95,1.025,z+s*.422,.003) for s in(-1,1)];box(.022,.05,.84,DK2,6.95,2.035,z,.003)
    # entrance: two-leaf lattice door, transom, the street behind
    for z in(-5.4,-4.4):box(.12,2.16,.08,DK2,-7.0,1.08,z,.008)
    box(.12,.09,1.08,DK2,-7.0,2.1,-4.9,.008);box(.14,.02,1.0,DK2,-7,.01,-4.9,.004)
    for k,(z,x) in enumerate(((-5.13,-6.985),(-4.67,-7.02))):
        for s in(-1,1):box(.03,2.02,.05,MD,x,1.03,z+s*.22,.004)
        for y,h in((.06,.1),(.52,.06),(2.02,.05)):box(.03,h,.44,MD,x,y,z,.004)
        box(.012,.42,.4,DK,x,.3,z,.002,'y')
        for i in range(1,6):box(.016,1.46,.014,MD,x,1.27,z-.2+i*.0667,.002)
        for i in range(1,5):box(.012,.013,.4,MD,x,.55+i*.29,z,.002)
        wallZ(z-.2,z+.2,.55,2.0,x-.004,1,GLSf)
    box(.012,.16,.03,BLK,-6.968,1.05,-4.93,.004)
    pic('street',2.6,2.7,-8.3,1.25,-4.9,pi/2,e=(1,.35));flat(-8.4,-7.05,-6,-3.8,-.002,1,M('ston',0x3a3936,.6))
    # morijio, umbrella stand with three umbrellas, a mat
    for z in(-5.56,-4.24):lathe([(0,0),(.05,0),(.062,.012),(.058,.013),(.045,.006),(0,.006)],CER,-6.86,0,z,16);lathe([(.038,.006),(.03,.03),(.0,.075)],WHT,-6.86,0,z,10)
    box(.62,.014,.95,RUB,-6.55,.007,-4.9,.004)
    with at(-6.78,0,-3.95,pi/2):
        for y in(.09,.5):
            for s in(-1,1):box(.5,.016,.016,IRON,0,y,s*.12,.003);box(.016,.016,.24,IRON,s*.25,y,0,.003)
        for sx in(-1,1):
            for sz in(-1,1):box(.016,.52,.016,IRON,sx*.25,.26,sz*.12,.003)
        box(.5,.012,.24,IRON,0,.03,0,.003)
        for i,(x,m) in enumerate(((-.15,M('flat',0x1d2a4a,.6)),(.02,PCL),(.16,BLK))):
            with at(x,.04,0,i*1.3,1,.06,.05-.04*i):lathe([(0,0),(.004,.02),(.022,.1),(.034,.42),(.012,.62),(.006,.64)],m,0,0,0,9);tube([(0,.62,0),(0,.76,0),(0,.8,.012),(0,.812,.035),(0,.795,.055),(0,.77,.056)],.0075,[MD,WP,BLK][i],6,3)
    # air conditioner cassette, speaker, smoke detectors, sprinklers, exit sign, cable duct
    with at(-.0,HD-.17,-6.45):loft([(.9,.9,.04,-.02),(.92,.92,.05,-.012),(.92,.92,.05,.004),(.8,.8,.03,.01)],WP,0,0,0,3);box(.42,.004,.42,M('flat',0x9b9c98,.7),0,-.0215,0,.0);[box(.4,.004,.006,WP,0,-.0245,-.19+i*.0345,0) for i in range(12)]
    with at(-.0,HD-.17,-6.45):[box(*((.6,.006,.05) if i<2 else (.05,.006,.6)),BLK,*((0,-.021,(-1)**i*.36) if i<2 else ((-1)**i*.36,-.021,0)),0) for i in range(4)]
    for x,z in((-4.6,-6.0),(4.9,-7.7),(-1.2,-9.0)):lathe([(0,-.035),(.03,-.035),(.048,-.012),(.05,0)],WP,x,HD-.0,z,16)
    for x,z in((-6.5,-4.05),(6.4,-10.0)):box(.16,.22,.15,BLK,x,2.52,z,.008);[lathe([(0,.004),(q*.6,.0),(q,.008),(q*1.1,.008)],M('flat',0x303030,.5),x,2.52+o,z-.076 if z>-5 else z+.076,14,(-pi/2 if z>-5 else pi/2,0,0)) for q,o in((.05,-.04),(.02,.06))]
    pic('exit',.4,0,-6.9,2.36,-4.9,pi/2,e=(1,1.3));box(.05,.17,.43,WP,-6.93,2.36,-4.9,.005)
# ============================================================ kitchen shell
with grp('K'):
    flat(-3.7,3.7,-3.3,3.0,0,1,QT)
    P=lambda *a:None;H1=1.92;PW=M('flat',0xe4e0d3,.6)
    wallX(-3.7,3.7,0,H1,3.0,-1,WT);wallX(-3.7,3.7,H1,HK,3.0,-1,PW);wallZ(-3.4,3.0,0,H1,-3.7,1,WT);wallZ(-3.4,3.0,H1,HK,-3.7,1,PW);wallZ(-3.4,3.0,0,H1,3.7,-1,WT);wallZ(-3.4,3.0,H1,HK,3.7,-1,PW)
    for a in((-3.7,3.7,'x',2.996),):box(7.4,.02,.012,WP,0,H1,2.994,.003)
    for s in(-1,1):box(.012,.02,6.4,WP,s*3.694,H1,-.2,.003)
    # cove base
    box(7.4,.08,.012,M('flat',0x5b2f22,.4),0,.04,2.994,.003);[box(.012,.08,6.3,M('flat',0x5b2f22,.4),s*3.694,.04,-.15,.003) for s in(-1,1)]
    flat(-3.7,3.7,-3.39,3.0,HK,-1,CEI)
    for x in(-2.775,-1.85,-.925,0,.925,1.85,2.775):box(.012,.004,6.4,M('flat',0xbdb9ae,.7),x,HK-.001,-.2,0,'z')
    for z in(-2.4,-1.5,-.6,.3,1.2,2.1):box(7.4,.004,.012,M('flat',0xbdb9ae,.7),0,HK-.001,z,0,'x')
    for x in(-1.6,1.1):
        for z in(-1.2,1.4):
            prism([(-.12,.05),(-.12,.03),(-.05,0),(.05,0),(.12,.03),(.12,.05)],1.25,WP,x,HK-.052,z);box(.075,.022,1.2,TUBE,x,HK-.058,z,.008)
    # ceiling exhaust grille, supply grille
    for x,z in((-.2,.1),):box(.5,.012,.5,WP,x,HK-.006,z,.004);[box(.44,.006,.012,M('flat',0xa9a79f,.6),x,HK-.014,z-.2+i*.04,.001) for i in range(11)]
    # drain with its grating
    box(.24,.004,4.5,SSd,-2.62,.002,.05,.001)
    for i in range(112):box(.17,.006,.012,SS,-2.62,.006,-2.15+i*.0395,0)
    for s in(-1,1):box(.012,.01,4.5,SS,-2.62+s*.1,.005,.05,.001)
    for x,z,l in((2.42,-.65,1.4),(-2.2,-.6,1.5),(-.4,1.98,2.4)):
        w=(.7,l) if l<2 else (l,.55);box(w[0],.014,w[1],RUB,x,.007,z,.005)
        for i in range(int(w[1]/.1)):box(w[0]-.06,.004,.03,BLK,x,.0155,z-w[1]/2+.07+i*.1,.001)
# header over the pass: kitchen face, dining face; end pillars; passage noren
with grp('K'):
    wallX(-3.7,3.7,2.05,HK,-3.39,1,PW);flat(-3.7,3.7,-3.51,-3.39,2.05,-1,DK)
    box(6.4,.03,.02,SS,-.5,2.075,-3.375,.004);box(6.4,.02,.012,SS,-.5,2.05,-3.366,.003)
    wallZ(-3.4,-2.7,0,2.05,-3.695,1,WT)
    box(.11,2.05,.88,PW,2.705,1.025,-3.29,.01);box(.02,.14,.09,WP,2.768,1.3,-3.0,.004)
with grp('D'):
    wallX(-3.7,3.7,2.05,HD,-3.51,-1,PL);box(7.4,.09,.05,DK2,0,2.07,-3.525,.006,'x');box(7.4,.05,.035,DK2,0,2.66,-3.525,.005,'x')
    box(.14,2.05,.16,DK2,-3.63,1.025,-3.52,.01);box(.14,2.05,.14,DK2,2.705,1.025,-3.77,.01);box(.14,2.05,.16,DK2,3.68,1.025,-3.5,.01)
    # short noren along the counter: seven cloths, gently waved
    for i in range(7):
        x0=-3.5+i*.88;u=PR['mark']
        def f(a,b,x0=x0,i=i):return(x0+a*.86,2.035-b*.24,-3.565-.012*math.sin(a*9+i)*b-.008*math.sin(a*23+i*2)*b)
        surf(lambda a,b:f(a,1-b),10,3,INDI,(.86,.24),two=1)
        if i in(1,3,5):pic('mark',.17,0,x0+.43,1.915,-3.585,pi)
        else:pic('sen3',.075,0,x0+.43,1.92,-3.585,pi)
    tube([(-3.55,2.045,-3.565),(2.66,2.045,-3.565)],.009,LT,8,1)
    # noren of the staff passage
    for i in range(2):
        x0=2.8+i*.42;surf(lambda a,b:(x0+a*.4,1.70+b*.34,-3.45-.016*math.sin(a*8+i*2)*(1-b)-.006*math.sin(a*21)*(1-b)),9,4,INDI,(.4,.34),two=1)
        pic('sen%d'%(1 if i else 0),.0,.0,0,0,0) if 0 else None
    pic('staff',.17,0,3.02,1.86,-3.474,pi);tube([(2.76,2.045,-3.45),(3.66,2.045,-3.45)],.009,LT,8,1)
