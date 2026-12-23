# street furniture and trees, real sizes in metres -> models/street.glb (each root node is one piece)
import os,sys,json,struct,math,random,numpy as np
os.environ['SH']='ramen';sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../shop');import lib
from lib import *
random.seed(5);C=lambda c,r=.5:M('flat',c,r)
_cy=lib.cyl
def cyl(a,b,h,m,x,y,z,seg=16,bv=.002,**k):return _cy(a,b,h,m,x,y,z,seg,0 if seg<16 else bv,**k)
NODES=[];GF=np.array(GA['flat'])
def piece(name,fn):
    lib.OUT.clear();LF.clear();fn();P=[];N=[];K=[]
    for o in lib.OUT:P.append(o['T'].reshape(-1,3));N.append(o['N'].reshape(-1,3));K.append(np.repeat(np.clip(o['m']['t']*GF,0,1)[None]**(1/2.2),len(P[-1]),0)*o.get('sh',1))
    prim=[]
    if P:prim.append((0,np.concatenate(P),np.concatenate(N),None,np.concatenate(K)))
    if LF:prim.append((1,*(np.concatenate([l[i] for l in LF]) for i in range(4))))
    NODES.append((name,prim));print(name,[len(p[1])//3 for p in prim])
LF=[]
# ---- foliage cards: centre, two directions; normals point away from the crown's middle so that it shades like one round body
CELL=[(0,0),(1,0),(0,1),(1,1)]
def card(c,u,v,cell,cen,sh,crossed=1):
    c=np.asarray(c,float);cx,cy=CELL[cell];e=.004;uv=[(cx/2+e,cy/2+.5-e),(cx/2+.5-e,cy/2+.5-e),(cx/2+.5-e,cy/2+e),(cx/2+e,cy/2+e)]
    q=[c-u-v,c+u-v,c+u+v,c-u+v];ix=[0,1,2,0,2,3];P=np.array([q[i] for i in ix]);n=P-np.asarray(cen);n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-6);n[:,1]+=.35;n/=np.linalg.norm(n,axis=1,keepdims=True)
    k=np.ones(3)*sh;kk=np.array([k*(1.06 if i>1 else .86) for i in ix]);LF.append((P,n,np.array([uv[i] for i in ix]),np.clip(kk,0,1)))
def rv():v=np.random.RandomState(random.randrange(1<<30)).normal(size=3);return v/np.linalg.norm(v)
def crown(cen,rad,n,size,cells,low=.5,tint=(1,1,1)):
    cen=np.array(cen,float);rad=np.array(rad,float)
    for i in range(n):
        d=rv()
        if d[1]<-.55:d[1]*=-1
        r=random.uniform(.55,1.) if i%4 else random.uniform(.15,.5);p=cen+d*rad*r;out=d*np.array([1,.8,1])+rv()*.45+np.array([0,.35,0]);out/=np.linalg.norm(out)
        side=np.cross(out,rv());side/=np.linalg.norm(side);s=size*random.uniform(.8,1.2);sh=(.62+.38*r**2)*(low+(1-low)*np.clip((p[1]-cen[1]+rad[1])/(2*rad[1]),0,1))*random.uniform(.9,1.08)
        card(p,side*s/2,out*s/2,random.choice(cells),cen,sh*np.array(tint))
BARK=C(0x6b5f52,.9);BARK2=C(0x54483c,.9)
def limb(a,b,r0,r1,m,bend=.12,seg=7,res=4):
    a,b=np.array(a,float),np.array(b,float);L=np.linalg.norm(b-a);mid=(a+b)/2+rv()*L*bend;pts=[a*(1-t)**2+2*mid*t*(1-t)+b*t*t for t in np.linspace(0,1,res+1)]
    F=[];P=[];pv=None
    for i,p in enumerate(pts):
        d=pts[min(i+1,res)]-pts[max(i-1,0)];d/=np.linalg.norm(d);x=np.cross(d,[0,0,1] if abs(d[2])<.9 else [1,0,0]);x/=np.linalg.norm(x);y=np.cross(d,x);r=r0+(r1-r0)*i/res
        for k in range(seg):t=k/seg*2*pi;P.append(p+(x*math.cos(t)+y*math.sin(t))*r*(1+.10*math.sin(3*t+i)))
        if i:
            for k in range(seg):u,v=(i-1)*seg,(k+1)%seg;F+=[(u+k,u+seg+k,u+seg+v),(u+k,u+seg+v,u+v)]
    P=np.array(P);T=P[np.array(F)];n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]).sum(0);F=np.array(F);cn=np.cross(T[0,1]-T[0,0],T[0,2]-T[0,0]);
    if cn@(T[0].mean(0)-pts[0])<0:F=F[:,::-1]
    add(P,F,m,ang=80);return b
def zelkova(seed,H=6.4):
    random.seed(seed);t=limb((0,-.05,0),(.03,2.1,.02),.15,.105,BARK,.02,9,3);cen=np.array([0,H*.68,0]);cr=[]
    for k in range(6):
        a=k*1.05+random.uniform(-.2,.2);r=random.uniform(.95,1.35);b=(math.cos(a)*r,H*random.uniform(.62,.86),math.sin(a)*r);limb(t,b,.062,.018,BARK,.10,6,4)
        for j in range(2):p=np.array(t)*.45+np.array(b)*.55;q=np.array(b)*.9+rv()*np.array([.8,.5,.8]);limb(p,q,.026,.008,BARK,.15,4,3);cr.append(q)
    crown((0,H*.70,0),(1.55,1.75,1.55),190,.98,[0,1],.62)
def camphor(seed,H=5.0):
    random.seed(seed);t=limb((0,-.05,0),(.05,1.55,-.02),.20,.15,BARK2,.03,10,3)
    for k in range(6):
        a=k*1.05+.3;b=(math.cos(a)*1.25,H*random.uniform(.55,.80),math.sin(a)*1.25);limb(t,b,.085,.022,BARK2,.12,6,4);limb(np.array(t)*.4+np.array(b)*.6,np.array(b)+rv()*.6,.03,.01,BARK2,.15,4,3)
    for c,r,n in(((0,H*.72,0),(1.55,1.15,1.55),110),((.9,H*.60,.3),(.9,.7,.9),34),((-.85,H*.62,-.4),(.95,.75,.95),34),((.1,H*.60,-1.0),(.9,.65,.8),26),((-.2,H*.58,1.0),(.9,.65,.8),26)):crown(c,r,n,.98,[2],.58)
def slim(seed,H=6.0): # a young tree in a tree pit, held by its frame
    random.seed(seed);t=limb((0,-.05,0),(0,2.3,0),.075,.05,BARK,.02,7,3);limb(t,(0,H*.93,0),.05,.01,BARK,.03,6,4)
    for k in range(9):a=k*2.4;y=2.2+k*.36;l=.85*(1-k*.07);limb((0,y,0),(math.cos(a)*l,y+.55,math.sin(a)*l),.022,.006,BARK,.12,4,3)
    crown((0,H*.64,0),(.95,1.95,.95),120,.80,[0,1],.62)
    W=C(0x7a6146,.8)
    for s in(-1,1):cyl(.032,.036,1.5,W,s*.33,.75,0,8)
    cyl(.03,.03,.78,W,0,1.28,0,8,r=(0,0,pi/2));cyl(.075,.075,.10,C(0x5a4a34,.95),0,1.28,0,10)
def shrub(seed):
    random.seed(seed);crown((0,.36,0),(.42,.34,.42),30,.42,[3],.55)
def hedge(seed): # one metre, .62 deep, .72 tall
    random.seed(seed);D_=C(0x1b2a16,.95);box(1.0,.62,.46,D_,0,.33,0,.001)
    for i in range(46):
        f=random.random();x=random.uniform(-.5,.5)
        if f<.38:p,out=(x,.70+random.uniform(-.03,.03),random.uniform(-.27,.27)),np.array([0,1,0.])
        else:s=random.choice((-1,1));p,out=(x,random.uniform(.10,.66),s*(.29+random.uniform(-.02,.03))),np.array([0,.25,s*1.])
        out=out/np.linalg.norm(out)+rv()*.28;out/=np.linalg.norm(out);u=np.cross(out,rv());u/=np.linalg.norm(u);v=np.cross(out,u);s=.21;h=(p[1]/.7);card(p,u*s,v*s,3,(p[0],.25,0),.62+.38*h+random.uniform(-.05,.06))
# ---- signals
GY=C(0xb9bcb8,.45);GYd=C(0x9ea19e,.5);BLK_=C(0x17191a,.5);DK=C(0x2b2d2e,.6);ZN=C(0xa6aaab,.45);CONC=C(0xb4b0a6,.9);CONCd=C(0x9b978e,.9);INS=C(0xe9e8e0,.2);BRN=C(0x5a3222,.3)
def rrect(w,h,r,n=6):
    p=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,pi/2),(-w/2+r,-h/2+r,pi),(w/2-r,-h/2+r,1.5*pi)):p+=[(cx+r*math.cos(a0+i/n*pi/2),cy+r*math.sin(a0+i/n*pi/2)) for i in range(n+1)]
    return p
def visor(x,y,z,r,l,m,a0=-.18,a1=pi+.18,n=18):
    P=[];F=[]
    for i in range(n+1):
        a=a0+(a1-a0)*i/n;k=.45+.55*max(0,math.sin(a))**.6;c,s=math.cos(a),math.sin(a)
        for rr,zz in((r,0),(r,l*k),(r-.008,l*k),(r-.008,0)):P.append((x+c*rr,y+s*rr,z+zz))
        if i:
            for q in range(3):u,v=(i-1)*4+q,i*4+q;F+=[(u,v,v+1),(u,v+1,u+1)]
    add(P,F,m,ang=40)
def sigv(): # three 300 mm lamps in a row, the box 1.26 x .43; the lamp faces are the game's own discs at z .062
    prism(rrect(1.27,.43,.20),.13,GY,0,0,0);prism(rrect(1.21,.37,.17),.012,BLK_,0,0,.066)
    for i in(-1,0,1):x=i*.40;lathe([(.152,0),(.165,.0),(.165,.022),(.150,.022)],DK,x,0,.070,26,r=(pi/2,0,0));visor(x,0,.075,.166,.19,GY)
    prism(rrect(1.18,.34,.15),.05,GYd,0,0,-.085)
    for s in(-1,1):box(.05,.26,.05,ZN,s*.33,.30,-.03,.006);cyl(.045,.045,.10,ZN,s*.33,.40,-.03,12,r=(0,0,pi/2))
def armv(): # the outreach arm: two tubes, tapered, along +x from the pole; length 3.75
    tube([(0,0,0),(1.2,.06,0),(3.9,.09,0)],[.05,.045,.036],ZN,10);tube([(0,-.62,0),(.9,-.30,0),(1.9,.02,0)],[.034,.032,.028],ZN,8);cyl(.105,.105,.16,ZN,0,0,0,16);cyl(.105,.105,.14,ZN,0,-.62,0,16)
def polev():
    cyl(.082,.095,6.3,ZN,0,3.15,0,18);cyl(.10,.03,.09,ZN,0,6.34,0,18);cyl(.17,.17,.03,ZN,0,.015,0,20);[cyl(.018,.018,.05,ZN,math.cos(a)*.13,.05,math.sin(a)*.13,6) for a in np.arange(4)*pi/2+.78]
    box(.36,.62,.24,GY,0,2.75,-.20,.02);box(.30,.52,.01,GYd,0,2.75,-.325,.004);box(.05,.10,.02,DK,.10,2.72,-.335);tube([(0,2.42,-.18),(0,2.2,-.12),(0,2.0,-.10)],.018,GYd,6);cyl(.098,.098,.9,C(0xe8b820,.6),0,.62,0,18)
    for i in range(5):cyl(.0995,.0995,.09,BLK_,0,.26+i*.18,0,18)
def ped(): # walkers' signal: the two square lamps are the game's own pictures at z .075 (top: stop, bottom: go)
    cyl(.057,.057,3.55,ZN,0,1.775,0,14);cyl(.12,.12,.025,ZN,0,.012,0,16);cyl(.06,.02,.05,ZN,0,3.57,0,14)
    with at(0,2.86,.17):
        box(.36,.78,.13,GY,0,0,0,.02)
        for y in(.185,-.185):
            box(.31,.31,.02,BLK_,0,y,.062,.006);T=[(-.165,.14,.0),(-.165,.165,.0)];box(.33,.012,.17,GY,0,y+.172,.145,.003);[box(.012,.22,.15,GY,s*.162,y+.06,.135,.003) for s in(-1,1)]
        for y in(.30,-.30):box(.05,.04,.16,ZN,0,y,-.13,.005)
    box(.13,.20,.09,C(0xe8c020,.5),0,1.05,.09,.012);cyl(.022,.022,.02,C(0xc02820,.4),0,1.06,.145,14,r=(pi/2,0,0));box(.09,.035,.004,INS,0,1.115,.137,.001)
# ---- the utility pole; the wires start at y 9.09 (x 0, +-.88) and 7.92 (x +-.88)
def upole():
    cyl(.105,.185,11.2,CONC,0,5.55,0,14)
    for y in(9.0,7.83):
        for s in(-1,1):box(2.05,.075,.075,ZN,0,y-.045,s*.13,0)
        cyl(.015,.015,.4,ZN,0,y-.045,0,4,r=(pi/2,0,0))
        for x in((-.88,0,.88) if y>8 else(-.88,.88)):
            lathe([(.0,.0),(.045,.0),(.05,.02),(.03,.035),(.052,.055),(.03,.07),(.045,.09),(.02,.11),(0,.112)],INS,x,y-.01,.0 if x else .13,7);cyl(.012,.012,.12,ZN,x,y-.06,0 if x else .13,4)
def upoled():
    # cut-out switches, transformers on their bracket, the down leads
    for x in(-.5,.5):lathe([(0,0),(.05,0),(.055,.03),(.04,.05),(.06,.09),(.04,.12),(.055,.16),(.03,.20),(0,.2)],BRN,x,8.55,.18,7)
    for s in(-1,1):
        with at(s*.40,6.62,.16):
            lathe([(0,0),(.225,0),(.235,.02),(.235,.70),(.245,.71),(.245,.75),(.20,.79),(0,.80)],GYd,0,0,0,14)
            for k in range(7):a=k/7*2*pi;box(.012,.5,.045,GYd,math.cos(a)*.25,.34,math.sin(a)*.25,0,r=(0,-a+pi/2,0))
            for q in(-.09,.09):lathe([(0,0),(.028,0),(.034,.04),(.022,.06),(.032,.09),(.015,.13),(0,.13)],INS,q,.79,.04,6)
            tube([(0,.95,.04),(s*.05,1.3,.0),(-s*.1,1.75,.0)],.010,BLK_,5)
    box(1.35,.07,.10,ZN,0,6.58,.10,0);box(1.35,.07,.10,ZN,0,6.58,-.10,0);[tube([(s*.6,6.56,.1),(s*.10,6.05,.1)],.018,ZN,6) for s in(-1,1)]
    # telephone cables' closures, meters of slack, bands, step bolts, number plates and the painted ad
    for s in(-1,1):cyl(.075,.075,.52,DK,s*.42,5.72,.05,8,r=(0,0,pi/2));cyl(.05,.075,.05,DK,s*.42+.285,5.72,.05,8,r=(0,0,-pi/2))
    box(1.3,.05,.05,ZN,0,5.80,0,0);tube([(.15,5.7,.12),(.24,5.35,.14),(.02,5.2,.17),(-.18,5.4,.15),(-.1,5.7,.12)],.012,BLK_,5)
    for i in range(14):y=2.1+i*.45;s=1 if i%2 else -1;cyl(.009,.009,.17,ZN,s*(.185-.007*y+.075),y,0,4,r=(0,0,pi/2))
    for y in(1.95,2.95,6.2,7.6,8.6):cyl(.19-.0068*y,.19-.0068*y,.045,ZN,0,y,0,12)
    cyl(.1915,.1915,1.35,C(0x2a2c2c,.8),0,.72,0,14)
    for i in range(6):cyl(.1935,.1935,.10,C(0xe4b41c,.6),0,.16+i*.225,0,14)
    tube([(.15,.0,.09),(.15,4.4,.075),(.12,6.4,.06)],.026,GYd,7);tube([(-.13,0,.12),(-.12,3.2,.10)],.017,DK,6)
def bench_(): pass
# ---- a street lamp: tapered steel, LED head (the lens is a separate piece lit by the game)
def lampP():
    cyl(.042,.075,5.0,DK,0,2.5,0,14);lathe([(0,0),(.14,0),(.14,.03),(.11,.06),(.10,.5),(.078,.54),(0,.54)],DK,0,0,0,18);tube([(0,4.95,0),(0,5.12,.05),(0,5.2,.30),(0,5.2,.62)],[.04,.036,.032,.03],DK,8);box(.20,.055,.52,DK,0,5.20,.82,.02);box(.06,.12,.012,GYd,0,.32,.10,.003)
def lampL():box(.15,.012,.40,INS,0,5.166,.84,.002)
piece('T0',lambda:zelkova(3));piece('T1',lambda:zelkova(8));piece('T2',lambda:camphor(5));piece('T3',lambda:slim(4));piece('SH0',lambda:shrub(1));piece('SH1',lambda:shrub(2));piece('HDG',lambda:hedge(3));piece('HDH',lambda:hedge(9))
piece('SIG',sigv);piece('ARM',armv);piece('POL',polev);piece('PED',ped);piece('UP',upole);piece('UPD',upoled)
# ---- glb
bufs=[];views=[];acc=[]
def put(a,comp,typ,tgt,norm=False,mm=False):
    b=a.tobytes();b+=b'\0'*(-len(b)%4);o=sum(map(len,bufs));bufs.append(b);views.append(dict(buffer=0,byteOffset=o,byteLength=a.nbytes,**({'target':tgt} if tgt else {})))
    if comp is None:return len(views)-1
    d=dict(bufferView=len(views)-1,componentType=comp,count=len(a),type=typ)
    if norm:d['normalized']=True
    if mm:d['min']=a.min(0).tolist();d['max']=a.max(0).tolist()
    acc.append(d);return len(acc)-1
meshes=[];nodes=[]
for name,prim in NODES:
    pr=[]
    for mi,P,N,U,K in prim:
        A=np.c_[P.astype('f4').round(4),N.astype('f4').round(3),(U if U is not None else np.zeros((len(P),2))).astype('f4').round(5),K.astype('f4').round(3)];u,inv=np.unique(A,axis=0,return_inverse=True);inv=inv.ravel().astype('<u2' if len(u)<65536 else '<u4')
        at_=dict(POSITION=put(u[:,:3].astype('<f4'),5126,'VEC3',34962,mm=True));n=np.zeros((len(u),4),'i1');n[:,:3]=np.round(u[:,3:6]*127);bv=dict();b=n.tobytes();o=sum(map(len,bufs));bufs.append(b);views.append(dict(buffer=0,byteOffset=o,byteLength=len(b),byteStride=4,target=34962));acc.append(dict(bufferView=len(views)-1,componentType=5120,normalized=True,count=len(u),type='VEC3'));at_['NORMAL']=len(acc)-1
        c=np.full((len(u),4),255,'u1');c[:,:3]=np.round(np.clip(u[:,8:11],0,1)*255);b=c.tobytes();o=sum(map(len,bufs));bufs.append(b);views.append(dict(buffer=0,byteOffset=o,byteLength=len(b),byteStride=4,target=34962));acc.append(dict(bufferView=len(views)-1,componentType=5121,normalized=True,count=len(u),type='VEC3'));at_['COLOR_0']=len(acc)-1
        if U is not None:at_['TEXCOORD_0']=put(np.round(u[:,6:8]*65535).astype('<u2'),5123,'VEC2',34962,True)
        pr.append(dict(attributes=at_,indices=put(inv.reshape(-1,1),5123 if inv.dtype.itemsize==2 else 5125,'SCALAR',34963),material=mi))
    meshes.append(dict(primitives=pr));nodes.append(dict(name=name,mesh=len(meshes)-1))
img=open(os.path.dirname(os.path.abspath(__file__))+'/leaf.webp','rb').read();iv=put(np.frombuffer(img,'u1'),None,None,None)
J=dict(asset=dict(version='2.0'),extensionsUsed=['EXT_texture_webp'],scene=0,scenes=[dict(nodes=list(range(len(nodes))))],nodes=nodes,meshes=meshes,accessors=acc,bufferViews=views,images=[dict(bufferView=iv,mimeType='image/webp')],samplers=[dict(magFilter=9729,minFilter=9987)],
  textures=[dict(extensions=dict(EXT_texture_webp=dict(source=0)),sampler=0)],materials=[dict(name='paint',pbrMetallicRoughness=dict(metallicFactor=0)),dict(name='leaf',doubleSided=True,alphaMode='MASK',alphaCutoff=.5,pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0))])
B_=b''.join(bufs);J['buffers']=[dict(byteLength=len(B_))];j=json.dumps(J,separators=(',',':')).encode();j+=b' '*(-len(j)%4);B_+=b'\0'*(-len(B_)%4)
open(sys.argv[1],'wb').write(b'glTF'+struct.pack('<II',2,28+len(j)+len(B_))+struct.pack('<II',len(j),0x4E4F534A)+j+struct.pack('<II',len(B_),0x004E4942)+B_);print(os.path.getsize(sys.argv[1])//1024,'KB')
