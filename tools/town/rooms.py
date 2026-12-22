# one room per kind of shop, seen square-on through its open front (W 5 x H 2.8, D 4): the game folds the picture back into a room
import bpy,sys,math,random,os
W,H,D=5.,2.8,4.;kind=sys.argv[1];SP=int(sys.argv[2]);random.seed(hash(kind)%999 if 0 else sum(map(ord,kind)));R=random.random;U=random.uniform
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.world=bpy.data.worlds.new('w')
MT={}
def mat(c,r=.5,m=0,e=0,img=None,tr=0):
    k=(c,r,m,e,img,tr)
    if k in MT:return MT[k]
    a=bpy.data.materials.new('m');a.use_nodes=True;b=a.node_tree.nodes['Principled BSDF'];h=c.lstrip('#');q=[(int(h[i:i+2],16)/255)**2.2 for i in(0,2,4)]
    b.inputs['Base Color'].default_value=(*q,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if tr:b.inputs['Transmission Weight'].default_value=tr;b.inputs['IOR'].default_value=1.4
    if e:b.inputs['Emission Color'].default_value=(*q,1);b.inputs['Emission Strength'].default_value=e
    if img:
        t=a.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath(img),check_existing=True);a.node_tree.links.new(t.outputs['Color'],b.inputs['Base Color'])
        if e:a.node_tree.links.new(t.outputs['Color'],b.inputs['Emission Color'])
    MT[k]=a;return a
BT={}
def geo(M):return BT.setdefault(M,([],[],[]))
def box(w,d,h,M,x,y,z,ry=0,uv=None): # x centre, y front-to-back centre, z bottom
    v,f,u=geo(M);n=len(v);c,s=math.cos(ry),math.sin(ry)
    for dx,dy,dz in[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]:
        a,b=dx*w/2,dy*d/2;v.append((x+a*c-b*s,y+a*s+b*c,z+dz*h))
    for q in[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)]:
        f.append([n+i for i in q]);U0=uv or(0,0,1,1);u.extend([(U0[0],U0[1]),(U0[2],U0[1]),(U0[2],U0[3]),(U0[0],U0[3])])
def cyl(r,h,M,x,y,z,n=14,r2=None,ax='z'):
    v,f,u=geo(M);o=len(v);r2=r if r2 is None else r2
    for k in range(n):
        a=k/n*6.2832;c,s=math.cos(a),math.sin(a)
        for rr,zz in((r,0),(r2,h)):v.append((x+c*rr,y+s*rr,z+zz) if ax=='z' else(x+zz-h/2,y+c*rr,z+s*rr) if ax=='x' else(x+c*rr,y+zz-h/2,z+s*rr))
    for k in range(n):
        j=(k+1)%n;f.append([o+k*2,o+j*2,o+j*2+1,o+k*2+1]);u.extend([(k/n,0),((k+1)/n,0),((k+1)/n,1),(k/n,1)])
    f.append([o+k*2+1 for k in range(n)]);u.extend([(.5,.5)]*n);f.append([o+k*2 for k in range(n)][::-1]);u.extend([(.5,.5)]*n)
def ball(r,M,x,y,z,sz=1,n=10):
    v,f,u=geo(M);o=len(v)
    for i in range(n+1):
        for j in range(n):a,b=i/n*math.pi,j/n*6.2832;v.append((x+r*math.sin(a)*math.cos(b),y+r*math.sin(a)*math.sin(b),z+r*sz*math.cos(a)))
    for i in range(n):
        for j in range(n):f.append([o+i*n+j,o+i*n+(j+1)%n,o+(i+1)*n+(j+1)%n,o+(i+1)*n+j]);u.extend([(0,0)]*4)
G=mat('#ffffff',.35,img='room/goods.png');BK=mat('#ffffff',.6,img='room/spines.png')
def cell():i=random.randrange(256);return(i%16/16+.002,1-(i//16+1)/16+.002,(i%16+1)/16-.002,1-(i//16)/16-.002)
def room(fl,wl,ce,fr=.35):
    box(W,D,.02,fl,0,D/2,-.02);box(W,.02,H,wl,0,D+.01,0);box(.02,D,H,wl,-W/2-.01,D/2,0);box(.02,D,H,wl,W/2+.01,D/2,0);box(W,D,.02,ce,0,D/2,H)
def panel(x,y,w,d,p,c='#fff6e8'):
    box(w,d,.03,mat(c,e=1.6*p),x,y,H-.035)
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=d;l.energy=p*22;h=c.lstrip('#');l.color=[(int(h[i:i+2],16)/255)**2.2 for i in(0,2,4)];o=bpy.data.objects.new('l',l);o.location=(x,y,H-.05);S.collection.objects.link(o)
def lamp(x,y,z,p,c='#ffc880',r=.07):
    ball(r,mat(c,e=6),x,y,z);l=bpy.data.lights.new('p','POINT');l.energy=p;l.shadow_soft_size=r;h=c.lstrip('#');l.color=[(int(h[i:i+2],16)/255)**2.2 for i in(0,2,4)];o=bpy.data.objects.new('p',l);o.location=(x,y,z-r-.03);S.collection.objects.link(o)
def goods(x0,x1,y,z,hs=(.12,.22),dp=.1,face=0,side=0):
    x=x0
    while x<x1-.05:
        w=U(.07,.15);h=min(U(*hs),hs[1]);c=cell();n=random.choice([1,1,2,3])
        for k in range(n):
            if x+w>x1:break
            if side:box(w,dp,h,G,y,x+w/2,z,face,c)
            else:box(w-.004,dp,h,G,x+w/2,y,z,0,c)
            x+=w
        x+=.006
STL=mat('#d8dadc',.4,.3);WH=mat('#f2f1ec',.5);BLK=mat('#141416',.4);WD=mat('#8a5a34',.45);WDD=mat('#3c2416',.4);WDL=mat('#c89a64',.5);CH=mat('#c8ccd0',.15,1);GLS=mat('#ffffff',.02,tr=1)
def shelfwall(z0,zs,M,back=.32,hs=(.12,.24)): # goods along the back and both side walls
    for z in zs:
        box(W-.1,back,.025,M,0,D-back/2,z-.025);goods(-W/2+.1,W/2-.1,D-back+.06,z,hs)
        for s in(-1,1):box(back,D-1.0,.025,M,s*(W/2-back/2),D/2+.2,z-.025);goods(.6,D-.45,s*(W/2-back+.06),z,hs,face=s*math.pi/2,side=1)
def gondola(y,w,x=0,h=1.35):
    box(w,.5,.12,STL,x,y,0);box(w,.03,h,WH,x,y,0)
    for z in(.14,.46,.78,1.08):
        for s in(-1,1):box(w,.22,.02,WH,x,y+s*.12,z-.02);goods(x-w/2+.03,x+w/2-.03,y+s*.17,z,(.14,.27),.08)
def bottles(x0,x1,y,z,cs=('#6a3410','#1f4a28','#c8b070','#3a1018','#101418','#8a9aa0')):
    x=x0
    while x<x1:
        M=mat(random.choice(cs),.12);h=U(.17,.21);cyl(.035,h,M,x,y,z,10);cyl(.013,.08,M,x,y,z+h,8);box(.05,.072,.08,mat(random.choice(['#efe6d0','#d8c8a0','#b03020','#1a2a4a'])),x,y,z+.06);x+=U(.085,.11)
def counter(y,M,T,x=0,w=W-.5,h=1.0,d=.5):box(w,d,h-.05,M,x,y,0);box(w+.06,d+.1,.05,T,x,y,h-.05)
def stool(x,y,M,h=.68):cyl(.17,.07,M,x,y,h-.07,18);cyl(.022,h-.07,CH,x,y,0,10);cyl(.19,.02,CH,x,y,0,18)
def table(x,y,w=.8,d=.7,M=WD,h=.72):box(w,d,.04,M,x,y,h-.04);[box(.05,.05,h-.04,M,x+a*(w/2-.05),y+b*(d/2-.05),0) for a in(-1,1) for b in(-1,1)]
def chair(x,y,r,M=WD,C=None):
    c,s=math.cos(r),math.sin(r);box(.4,.4,.05,C or M,x,y,.42,r);box(.4,.04,.38,M,x-s*.19*-1*-1,y+c*.19,.5,r)
    for a in(-1,1):
        for b in(-1,1):box(.035,.035,.42,M,x+c*a*.17-s*b*.17,y+s*a*.17+c*b*.17,0)
def pic(x,z,w,h,c=None,y=D-.02,e=0):box(w+.06,.03,h+.06,BLK,x,y,z-.03);box(w,.012,h,mat(c or random.choice(['#d8c8a8','#5a7a8a','#b86a4a','#e8e4da']),e=e),x,y-.02,z)
def plant(x,y,s=1.,z=0):
    cyl(.13*s,.28*s,mat('#e0dcd2',.6),x,y,z,16,.16*s);M=mat('#2f5a28',.5);M2=mat('#4a7a34',.5)
    for i in range(46):
        a,b=U(0,6.28),U(.1,1);v,f,u=geo(M if i%2 else M2);n=len(v);r=.34*s*b;h=z+(.3+.75*U(.3,1))*s;c,q=math.cos(a),math.sin(a);w=.05*s
        v+=[(x+c*r*.3-q*w*.2,y+q*r*.3+c*w*.2,h-.1*s),(x+c*r*.7-q*w,y+q*r*.7+c*w,h+.03*s),(x+c*r*1.3,y+q*r*1.3,h-.05*s),(x+c*r*.7+q*w,y+q*r*.7-c*w,h+.03*s)];f.append([n,n+1,n+2,n+3]);u+=[(0,0)]*4
def clothes(x0,x1,y,z,ax='x'):
    cyl(.012,x1-x0,CH,(x0+x1)/2,y,z,8,ax='x');t=x0+.05
    while t<x1:
        c=mat(random.choice(['#e8e4da','#2a2a2e','#8a9aa8','#b89878','#5a3a34','#3a4a3a','#d8cfc0','#20304a','#c8a8a0']),.85);h=U(.62,.95);box(U(.025,.05),.4,h,c,t,y,z-h-.04,U(-.12,.12));t+=U(.055,.085)
def k_konbini():
    room(mat('#dcdad4',.12),WH,mat('#f4f4f0'));[panel(x,y,.3,1.4,3,'#fbfaff') for x in(-1.5,0,1.5) for y in(1,3)]
    shelfwall(0,(.2,.55,.9,1.25,1.6),WH);gondola(1.35,3.2);gondola(2.5,3.2);box(W,.3,.35,mat('#1a7a3a',e=.6),0,D-.16,2.1)
def k_super():
    room(mat('#d8d2c4',.15),WH,mat('#f0eee8'));[panel(x,y,.3,1.4,3,'#fffaf0') for x in(-1.5,0,1.5) for y in(1,3)];shelfwall(0,(.2,.6,1.,1.4,1.8),STL)
    for x in(-1.1,1.1):
        box(1.5,.8,.7,WD,x,1.2,0)
        for i in range(90):ball(U(.035,.05),mat(random.choice(['#c8241c','#e88a1c','#5a8a2a','#e8c83a','#8a2a4a']),.35),x+U(-.7,.7),1.2+U(-.35,.35),.73+U(0,.05))
    gondola(2.5,3.2);box(W,.3,.35,mat('#e86a1c',e=.6),0,D-.16,2.2)
def k_ramen():
    room(mat('#6a5a4c',.3),mat('#e8dcc0',.6),mat('#4a3626'));[lamp(x,1.5,2.0,22,'#ffc070',.1) for x in(-1.6,-.5,.6,1.7)];[panel(x,3.4,.9,.3,2.2,'#fff0dc') for x in(-1.2,1.2)]
    counter(2.0,mat('#7a1a14',.4),WD);[stool(-2+i*.72,1.45,mat('#b0201a',.35)) for i in range(6)]
    counter(3.6,STL,CH,h=.9);[cyl(.2,.4,CH,x,3.6,.9,20) for x in(-1.4,-.8)];[cyl(.09,.07,WH,-.1+i*.22,3.55,.9+.0,16,.13) for i in range(8)];[box(.16,.02,.5,mat('#f2e8cc'),-2.2+i*.24,D-.03,1.8) for i in range(19)]
    for x in(-1.6,-.2,1.2):cyl(.03,.16,mat('#a01a14',.3),x,2.1,1.0,10);cyl(.03,.14,BLK,x+.09,2.1,1.0,10);box(.12,.08,.12,WD,x+.25,2.1,1.0)
    box(W,.06,.22,mat('#a01a14'),0,1.75,2.4)
def k_izakaya(red='#7a2018'):
    room(mat('#4a3222',.35),mat('#c8a878',.8),WDD);[lamp(x,1.7,1.95,20,'#ffb060',.11) for x in(-1.7,-.6,.5,1.6)];[lamp(x,3.3,2.2,14,'#ffb870',.08) for x in(-1.5,0,1.5)]
    counter(2.2,WDD,WDL);[stool(-2+i*.72,1.65,mat(red,.5)) for i in range(6)]
    for z in(1.3,1.65,2.0):box(W-.3,.22,.03,WDD,0,D-.12,z-.03);bottles(-2.2,2.25,D-.13,z,('#2a4a2a','#4a2a12','#c8c0a8','#1a3050','#7a4a1a'))
    [box(.14,.015,.42,mat('#f0e2be'),-2.2+i*.2,2.45,2.2) for i in range(22)];[box(.12,.12,2.8,WDD,x,D-.3,0) for x in(-2.4,2.4)]
    table(-1.6,.8);table(1.5,.8);[cyl(.04,.13,mat('#e8b030',.1),x,.75,.72,12) for x in(-1.7,-1.4,1.4,1.7)];[cyl(.08,.02,mat('#e8e4d8'),x,.9,.72,16) for x in(-1.55,1.3,1.65)]
def k_yakiniku():
    k_izakaya('#2a2a2c');[cyl(.13,.7,CH,x,.8,1.3,16) for x in(-1.6,1.5)]
def k_bar():
    room(mat('#2a1a14',.25),mat('#3a2018',.5),mat('#1a1210'));[lamp(x,1.6,2.0,9,'#ffb468',.06) for x in(-1.5,-.5,.5,1.5)]
    for z in(1.0,1.4,1.8,2.2):box(W-.4,.24,.025,WDD,0,D-.13,z-.025);bottles(-2.2,2.2,D-.12,z);box(W-.4,.02,.02,mat('#ffc070',e=1.6),0,D-.02,z+.33)
    counter(2.3,WDD,mat('#5a2a14',.12),h=1.08);[stool(-1.9+i*.76,1.7,mat('#6a1420',.35),.78) for i in range(6)];[cyl(.035,.1,GLS,-1.6+i*.8,2.2,1.08,12) for i in range(5)]
    [ (box(1.1,.5,.42,mat('#5a1420',.4),s*1.7,.75,0),box(1.1,.14,.5,mat('#5a1420',.4),s*1.7,1.0,.4)) for s in(-1,1)]
def k_karaoke():
    room(mat('#3a2a4a',.2),mat('#54386e',.6),mat('#1c1428'));[panel(x,2,.12,3.4,2.4,c) for x,c in((-1.6,'#e060ff'),(0,'#fff0f8'),(1.6,'#50b0ff'))]
    counter(2.8,mat('#e8e0f0',.3),mat('#20162c',.15),w=3);box(3,.02,.5,mat('#c050e0',e=1.4),0,2.53,.25);box(1.8,.05,1.0,BLK,0,D-.05,1.4);box(1.7,.02,.92,mat('#3090e0',e=2),0,D-.09,1.44)
    for s in(-1,1):
        box(.5,1.6,.42,mat('#e84a90',.4),s*2.1,1.2,0);box(.16,1.6,.5,mat('#e84a90',.4),s*2.38,1.2,.4)
        for z in(1.2,1.75):box(.03,1.6,.42,mat(random.choice(['#ffb040','#50d0b0','#ff5080','#60a0ff']),e=1.1),s*2.47,1.2,z)
def k_pachinko():
    room(mat('#7a2430',.2),mat('#f0e0b8',.5),mat('#e8d8b0'));[panel(x,2,.4,3.4,3,'#fff4d8') for x in(-1.4,1.4)]
    for s in(-1,1):
        for i in range(5):
            y=.7+i*.7;box(.3,.62,1.0,mat('#c8b070',.3,.8),s*2.3,y,.75);box(.02,.5,.62,mat(random.choice(['#ff5040','#40a0ff','#ffc020','#50e090','#e060ff']),e=1.5),s*2.14,y,1.0);box(.03,.3,.26,mat('#ffffff',e=2.0),s*2.12,y,1.2);cyl(.16,.06,mat('#a01a24',.3),s*1.7,y,.48,14);cyl(.03,.48,CH,s*1.7,y,0,8)
    for i in range(6):x=-1.75+i*.7;box(.6,.3,1.1,mat('#c8b070',.3,.8),x,D-.2,.75);box(.5,.02,.66,mat(random.choice(['#ff5040','#40a0ff','#ffc020','#50e090','#e060ff']),e=1.5),x,D-.37,1.0);box(.28,.02,.26,mat('#ffffff',e=2.0),x,D-.39,1.2)
def k_laundry():
    room(mat('#d8dcdc',.15),mat('#eef2f4',.5),WH);[panel(x,y,.3,1.4,3,'#f4faff') for x in(-1.4,1.4) for y in(1,3)]
    def mc(x,y,z,s=1):
        box(.72,.6,.86,mat('#e4e8ea',.3,.2),x,y,z)
        for r,d,M in((.27,.05,CH),(.22,.07,mat('#20303a',.05))):cyl(r,d,M,x,y-.31,z+.4,28,ax='y')
        box(.6,.02,.1,mat('#2a3036',.3),x,y-.31,z+.73);box(.1,.02,.05,mat('#60e080',e=3),x+.15,y-.325,z+.755)
    for i in range(6):mc(-2+i*.8,D-.32,.05);mc(-2+i*.8,D-.32,1.0)
    for s in(-1,1):
        for i in range(3):box(.6,.72,1.85,mat('#e4e8ea',.3,.2),s*2.18,1+i*.8,.05);[cyl(.23,.05,mat('#20303a',.05),s*1.87,1+i*.8,z,24,ax='x') for z in(.5,1.4)]
    box(1.8,.4,.06,WDL,0,1.7,.42);[box(.06,.36,.42,STL,x,1.7,0) for x in(-.8,.8)];[cyl(.22,.35,mat(c),x,1.0,0,16,.26) for x,c in((-1.2,'#f0f0ee'),(1.25,'#4a8ab8'))]
def k_sushi():
    room(mat('#b89a74',.35),mat('#efe4cc',.7),WDL);[lamp(x,1.8,2.1,20,'#ffe0b0',.08) for x in(-1.6,-.5,.6,1.7)];counter(2.2,WDL,mat('#d8b07a',.25));box(W-.7,.28,.24,GLS,0,2.4,1.0)
    for i in range(24):x=-2+i*.17;box(.11,.13,.05,mat(random.choice(['#e8623a','#c82a2a','#f0ece0','#f0b03a','#e89080']),.35),x,2.4,1.02)
    [(box(.42,.4,.06,mat('#2a3a5a',.7),-1.9+i*.76,1.55,.46),[box(.03,.03,.46,WDL,-1.9+i*.76+a*.17,1.55+b*.16,0) for a in(-1,1) for b in(-1,1)],box(.4,.03,.4,WDL,-1.9+i*.76,1.36,.5)) for i in range(6)]
    box(W-.6,.02,.7,mat('#1c2a4a',.8),0,D-.3,1.75);[box(.13,.015,.4,mat('#e0b880'),-2.1+i*.23,D-.02,1.1) for i in range(19)];plant(2.1,.7,.8)
def k_stairs():
    room(mat('#a09a8e',.25),mat('#d8d0c0',.7),WH);panel(0,1,.9,.5,2.5,'#fff4e0')
    for i in range(14):box(2.0,.28,.18,mat('#8a8478'),.9,1.2+i*.2,i*.19)
    box(.04,2.9,.04,CH,-.15,2.5,1.1);[box(.03,.03,1.0,CH,-.15,1.2+i*.4,max(0,i*.38)*.9) for i in range(5)]
    for r in range(3):
        for c in range(4):box(.02,.3,.2,mat('#b8bcc0',.3,.7),-W/2+.02,.8+c*.34,.9+r*.24)
    pic(-1.6,1.3,.9,1.1,'#e8e2d2');plant(-2.1,3.2)
def k_bakery():
    room(mat('#b08a60',.35),mat('#f0e4cc',.7),mat('#f4ece0'));[lamp(x,1.6,2.1,18,'#ffd8a0',.1) for x in(-1.6,0,1.6)];panel(0,3,3,.3,2.4,'#ffeed8')
    def bread(x0,x1,y,z):
        x=x0
        while x<x1:
            c=mat(random.choice(['#c07830','#a85a20','#d89a50','#e0b070','#8a4418']),.5);t=R()
            if t<.4:ball(.07,c,x,y,z+.045,.65)
            elif t<.7:
                for k in range(3):ball(.05,c,x-.05+k*.05,y,z+.04,.8)
            else:box(.1,.24,.1,c,x,y,z)
            x+=U(.13,.17)
    for z in(.55,.95,1.35,1.75):box(W-.4,.36,.03,WDL,0,D-.2,z-.03);bread(-2.2,2.3,D-.2,z);[ (box(.36,2.4,.03,WDL,s*2.3,2.2,z-.03),[ball(.065,mat(random.choice(['#c07830','#d89a50'])),s*2.28,1.2+i*.17,z+.04,.7) for i in range(13)]) for s in(-1,1)]
    table(0,1.5,2.2,.9);[bread(-1,1,1.3+k*.2,.72) for k in range(3)]
def k_cafe():
    room(mat('#7a5638',.35),mat('#d8cab4',.7),mat('#efe8dc'));[lamp(x,y,2.05,16,'#ffd09a',.1) for x in(-1.6,0,1.6) for y in(1.1,2.6)]
    counter(3.1,mat('#2c4a42',.5),WDL,w=3.4);box(.7,.45,.45,CH,-.7,3.1,1.0);box(1.0,.4,.35,GLS,.8,3.05,1.0)
    for z in(1.5,1.9):box(3.4,.22,.03,WDL,0,D-.13,z);[cyl(.04,.09,mat(random.choice(['#f0ece2','#2c4a42','#b8684a'])),-1.6+i*.13,D-.13,z+.03,12) for i in range(25)]
    for x in(-1.5,.2,1.7):table(x,1.2,.65,.65);chair(x-.5,1.25,1.57);chair(x+.5,1.25,-1.57)
    box(1.6,.03,.6,BLK,0,D-.03,2.15);plant(-2.15,2.6,1.2);plant(2.2,3.2,1.1)
def k_books():
    room(mat('#8a6a48',.35),mat('#e0d4bc',.7),mat('#efe8d8'));[panel(x,2,.25,3,2.6,'#fff0d8') for x in(-1.2,1.2)]
    for i in range(6):
        z=.1+i*.37;box(W-.1,.3,.03,WDD,0,D-.15,z);box(W-.2,.2,.29,BK,0,D-.15,z+.03,0,(R()*.3,0,1,1))
        for s in(-1,1):box(.3,2.9,.03,WDD,s*2.35,2.2,z);box(.2,2.8,.29,BK,s*2.35,2.2,z+.03,0,(0,0,.8,1))
    for x in(-.9,.9):
        box(1.3,.9,.75,WD,x,1.5,0)
        for a in range(6):
            for b in range(4):box(.15,.19,U(.03,.12),G,x-.5+a*.2,1.2+b*.22,.75,0,cell())
def k_wine():
    room(mat('#4a2e20',.3),mat('#5a4034',.7),mat('#2a1c16'));[lamp(x,1.7,2.1,15,'#ffc888',.08) for x in(-1.6,0,1.6)]
    for z in(.3,.75,1.2,1.65,2.1):
        box(W-.2,.3,.03,WDD,0,D-.16,z-.03);bottles(-2.3,2.3,D-.16,z,('#1c3a20','#3a1018','#2a1a10','#c8b888'))
        for s in(-1,1):box(.3,2.8,.03,WDD,s*2.33,2.2,z-.03);[(cyl(.037,.19,mat(random.choice(['#1c3a20','#3a1018']),.1),s*2.3,.95+i*.105,z,10),cyl(.013,.08,BLK,s*2.3,.95+i*.105,z+.19,8)) for i in range(25)]
    [(cyl(.3,.85,WD,x,1.4,0,24),cyl(.31,.04,BLK,x,1.4,.2,24),cyl(.31,.04,BLK,x,1.4,.62,24),bottles(x-.15,x+.18,1.4,.85)) for x in(-1.1,.9)]
def k_flower():
    room(mat('#9a9488',.4),mat('#e8e8e0',.7),WH);[panel(x,2,.3,3,2.8,'#fffaf0') for x in(-1.3,1.3)]
    for r in range(3):
        for i in range(11):
            x,y,z=-2.25+i*.45+U(-.05,.05),D-.35-r*.6,.75-r*.35;box(.44,.55,.02,WDL,-2.25+i*.45,y,z);cyl(.1,.26,STL,x,y,z+.02,12,.13);c=random.choice(['#d82a4a','#f0a0b8','#f4e048','#f8f4ec','#a060c0','#e8702a','#e04a80'])
            for k in range(16):a,q=U(0,6.28),U(0,.17);ball(.04,mat(c,.7),x+math.cos(a)*q,y+math.sin(a)*q,z+.48+U(0,.16),.8,6)
            for k in range(14):a=U(0,6.28);ball(.045,mat('#3a6a2a',.7),x+math.cos(a)*.13,y+math.sin(a)*.13,z+.36+U(0,.12),.4,5)
    plant(-2.0,1.2,1.4);plant(2.0,1.3,1.5);plant(-1.2,1.0,.9)
def k_gallery():
    room(mat('#c8c4bc',.12),mat('#f6f5f2',.8),WH);[panel(0,y,4,.08,2.6) for y in(1.2,2.8)];pic(-1.3,1.0,1.1,1.3,'#3a5a78');pic(.2,1.1,.9,.9,'#d8a848');pic(1.6,1.0,.9,1.3,'#a84838')
    for s in(-1,1):box(.03,1.2,1.0,mat('#486a5a' if s<0 else '#d8c4a8'),s*2.47,2.2,1.0)
    box(.4,.4,1.0,WH,-.8,1.8,0);ball(.17,mat('#2a2a2c',.2),-.8,1.8,1.2,1.3,20);box(1.4,.4,.42,WDL,.9,1.6,0)
def k_select():
    room(mat('#a89478',.35),mat('#ece8e0',.7),WH);[panel(x,2,.1,3.2,2.4,'#fff2e0') for x in(-1.2,0,1.2)];clothes(-2.2,-.5,D-.4,1.75);clothes(.5,2.2,D-.4,1.75);box(W-.4,.3,.03,WDL,0,D-.2,2.0);[box(.3,.24,.2,mat(random.choice(['#8a6a4a','#2a2a2e','#c8b89a'])),-2+i*.5,D-.2,2.03) for i in range(9)]
    table(0,1.6,1.8,.8,WDL);[[box(.3,.26,.035,mat(random.choice(['#e8e4da','#3a4a5a','#b89878','#5a3a34']),.9),-.65+i*.43,1.6,.72+k*.036) for k in range(5)] for i in range(4)];box(.6,.03,1.7,mat('#a8b4b8',.03,1),-.02,D-.03,.2)
    [clothes2(s) for s in(-1,1)]
def clothes2(s):
    cyl(.012,2.0,CH,s*2.15,2.2,1.6,8,ax='y')
    for i in range(26):h=U(.6,.95);box(.4,.04,h,mat(random.choice(['#e8e4da','#2a2a2e','#8a9aa8','#b89878','#3a4a3a','#20304a']),.85),s*2.15,1.25+i*.075,1.56-h)
def k_boutique():k_select()
def k_patis():
    room(mat('#e0d4c8',.15),mat('#f4e4e2',.6),WH);[lamp(x,1.7,2.1,14,'#ffe4c0',.1) for x in(-1.4,0,1.4)];panel(0,3.2,3.4,.2,2.4);counter(2.4,mat('#f4ece4',.3),mat('#e8dcd0',.1),w=3.8,h=.75);box(3.8,.55,.55,GLS,0,2.4,.75)
    for z in(.78,1.02):[(cyl(.055,.07,mat(random.choice(['#f8f0e0','#6a3420','#e8a0b0','#f0d070','#a8c070']),.4),-1.8+i*.15,2.3,z,16),ball(.02,mat('#c81a2a',.2),-1.8+i*.15,2.3,z+.085)) for i in range(25)]
    for z in(1.4,1.8):box(3.8,.25,.03,WDL,0,D-.14,z);[box(.18,.12,.2,mat(random.choice(['#e8a0b0','#f4ece0','#8a5a3a','#a8c8c0'])),-1.7+i*.26,D-.14,z+.03) for i in range(14)]
def k_trattoria():
    room(mat('#a05a3a',.4),mat('#ecdcbc',.8),WDL);[lamp(x,y,1.95,15,'#ffc880',.09) for x in(-1.5,0,1.5) for y in(1.1,2.6)]
    for x in(-1.5,0,1.5):
        for y in(1.1,2.6):box(.8,.75,.03,mat('#f4f0e8',.8),x,y,.71);box(.82,.77,.16,mat('#a82a20',.8),x,y,.56);table(x,y,.7,.65);chair(x-.55,y,1.57);chair(x+.55,y,-1.57);cyl(.09,.015,WH,x-.18,y,.745,16);cyl(.09,.015,WH,x+.18,y,.745,16);cyl(.03,.12,GLS,x,y+.15,.745,10)
    for z in(1.5,1.9):box(4,.2,.03,WDD,0,D-.12,z);bottles(-1.9,1.9,D-.12,z,('#1c3a20','#3a1018','#c8a040'))
def k_salon():
    room(mat('#cfc4b4',.2),mat('#f2ece2',.7),WH);[panel(x,2,.12,3.4,2.6,'#fff4e4') for x in(-1.4,1.4)]
    for x in(-1.7,-.55,.6,1.75):
        box(.66,.03,1.3,WDL,x,D-.03,.75);box(.58,.02,1.22,mat('#c8d4d8',.02,1),x,D-.05,.79);box(.7,.28,.04,WDL,x,D-.16,.72);[cyl(.025,.14,mat(random.choice(['#e8e0d0','#2a2a2a','#c89a7a'])),x-.2+k*.09,D-.14,.76,10) for k in range(4)]
        y=2.6;box(.5,.5,.12,BLK,x,y,.45);box(.5,.1,.55,BLK,x,y-.24,.55);[box(.07,.45,.18,BLK,x+s*.28,y,.55) for s in(-1,1)];cyl(.05,.45,CH,x,y,0,12);cyl(.26,.03,CH,x,y,0,24)
    plant(-2.15,1.2,1.3);box(1.3,.5,.42,mat('#8a9a8a',.7),1.6,1.0,0);counter(1.0,WDL,WH,x=-.6,w=1.2,h=1.0,d=.4)
def k_gym():
    room(mat('#b88a54',.12),mat('#e8e4d8',.7),WH);[panel(x,y,.9,.3,4) for x in(-1.4,1.4) for y in(1,3)];[box(.05,D,.004,mat('#e8f0f0'),x,D/2,0) for x in(-1.6,0,1.6)];cyl(.02,1.4,mat('#e8702a',.4),0,D-.45,2.1,10,ax='x');box(1.3,.04,.75,WH,0,D-.1,1.95);counter(1.2,WDL,WH,x=1.5,w=1.5,h=1.0);[ball(.12,mat('#d86a24',.6),-2+i*.27,1.0,.12) for i in range(4)]
def k_hospital():
    room(mat('#cfd8d4',.12),mat('#eef2ee',.6),WH);[panel(x,y,.6,.6,3,'#f8fcff') for x in(-1.4,0,1.4) for y in(1,2.8)];counter(3.0,mat('#e8e4d8',.4),WDL,w=3.6);box(3.6,.03,.35,mat('#1a8a5a',e=.8),0,D-.05,2.1)
    for y in(1.0,1.9):[ (box(.5,.48,.08,mat('#4a9a7a',.6),-1.8+i*.55,y,.4),box(.5,.06,.42,mat('#4a9a7a',.6),-1.8+i*.55,y-.24,.46)) for i in range(6)];box(3.4,.05,.05,STL,-.4,y,.3)
    plant(2.1,1.2,1.4)
def k_police():
    room(mat('#a8aca8',.25),mat('#e4e6e2',.6),WH);[panel(x,y,1.2,.25,3,'#f6faff') for x in(-1.2,1.2) for y in(1,3)];counter(2.2,mat('#b8bcc0',.4),mat('#5a6a7a',.3));[box(.5,.05,.34,BLK,x,2.4,1.1) for x in(-1.2,.8)]
    [box(.8,.4,1.9,mat('#9aa4aa',.4,.3),-2+i*.85,D-.22,0) for i in range(3)];pic(1.4,1.2,1.5,1.0,'#e8e8e0');[pic(.55,1.2+k*.5,.35,.42,c) for k,c in((0,'#2a4a8a'),(1,'#c84a3a'))];box(1.4,.42,.42,mat('#3a4a6a',.6),-1.2,1.0,0)
def k_arena():k_karaoke()
def k_station():k_stairs()
globals()['k_'+kind]()
def side(boards,shelf=None):
    for t in(-1,1):
        X=t*(W/2-.012);box(.03,D-.1,.95,mat(boards,.5),X,D/2,0);box(.05,D-.1,.04,mat(boards,.4),X,D/2,.95)
        y=.5
        while y<D-.7:
            w,h=U(.35,.6),U(.45,.75);c=random.choice(['#c8b890','#a83a28','#e8dcc0','#2a4a5a','#d8a040','#3a5a3a','#e8e2d4']);box(.03,w+.05,h+.05,BLK,X,y+w/2,1.2);box(.034,w,h,mat(c,.6),X,y+w/2,1.225);box(.038,w*.6,.05,mat('#201814'),X,y+w/2,1.3);box(.038,w*.55,h*.4,mat(random.choice(['#8a2a1a','#d8b060','#1a3a4a','#f0e8d8'])),X,y+w/2,1.4);y+=w+U(.12,.3)
if kind in('bar','izakaya','yakiniku','ramen','cafe','trattoria','sushi','patis'):side(dict(bar='#3a1c12',izakaya='#4a2c18',yakiniku='#2a2422',ramen='#7a1a14',cafe='#2c4a42',trattoria='#7a4a2a',sushi='#a87848',patis='#e8d4cc')[kind])
for M,(v,f,u) in BT.items():
    m=bpy.data.meshes.new('m');m.from_pydata(v,[],f);l=m.uv_layers.new();l.data.foreach_set('uv',[c for p in u for c in p]);m.materials.append(M);o=bpy.data.objects.new('o',m);S.collection.objects.link(o)
S.world.use_nodes=True;S.world.node_tree.nodes['Background'].inputs[0].default_value=(.02,.025,.035,1)
c=bpy.data.cameras.new('c');c.sensor_width=36;c.lens=36*D/W;c.clip_start=D-.05;o=bpy.data.objects.new('c',c);o.location=(0,-D,H/2);o.rotation_euler=(math.pi/2,0,0);S.collection.objects.link(o);S.camera=o
S.render.engine='CYCLES';S.cycles.samples=SP;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.cycles.sample_clamp_indirect=4;S.render.threads_mode='FIXED';S.render.threads=2;S.render.resolution_x=768;S.render.resolution_y=430
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=dict(konbini=-1.2,super=-1.0,laundry=-1.0,bar=2.8,izakaya=.7,yakiniku=.9,ramen=.5,gym=-1.2,hospital=-1.1,police=-1.0,flower=-.8,gallery=-.8,select=-.5,salon=-.6,stairs=-.2,pachinko=-.6,wine=2.0,cafe=.4).get(kind,.2);S.render.filepath=os.path.abspath(f'room/{kind}.png');bpy.ops.render.render(write_still=True)
