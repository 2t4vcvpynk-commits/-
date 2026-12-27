# Hanul: what the street, the hill and the airport share
from apcom import *
PRD=lambda c,r=.4:dict(M('flat',c,r),pr=1)
CABLE=M('flat',0x121214,.6);STEEL=M('stel',0x9aa0a4,.35,.85);DKM=M('flat',0x26282b,.4,.3);GRA=M('conc',0x8f8d89,.62);GRA2=M('conc',0x6d6b69,.6);GRA3=M('conc',0xa9a6a0,.6)
def cat(p,q,sag,m=None,r=.006,n=9):   # a hanging wire, returns points on it
    p=np.array(p,float);q=np.array(q,float);P=[p+(q-p)*t-np.array([0,sag*4*t*(1-t),0]) for t in np.linspace(0,1,n)];tube(P,r,m or CABLE,4,1,False);return lambda t:p+(q-p)*t-np.array([0,sag*4*t*(1-t),0])
def bulb(x,y,z,c=0xffd896,s=7,r=.032):cyl(.013,.013,.03,CABLE,x,y+r+.012,z,6,0);lathe([(0,-r),(r*.8,-r*.6),(r,0),(r*.7,r*.7),(0,r)],E_(c,0,s),x,y,z,7)
def garland(p,q,sag,step=.62,e=9,c=0xffd896,lit=3):
    f=cat(p,q,sag);L=math.dist(p,q);n=int(L/step)
    for i in range(n):
        w=f((i+.7)/n);bulb(w[0],w[1]-.045,w[2],c)
    for i in range(lit):w=f((i+.5)/lit);point((float(w[0]),float(w[1])-.12,float(w[2])),.05,e,(1,.80,.54))
def signbox(n,w,x,y,z,ry=0,e=1.05,t=.16,fr=None,h=0,lamp=0,both=0):
    h=h or w/PR[n][4]
    with at(x,y,z,ry):
        box(w+.07,h+.07,t,fr or DKM,0,0,0,.01);pic(n,w,h,0,0,t/2+.002,rough=.25,e=(0,e));both and pic(n,w,h,0,0,-t/2-.002,pi,rough=.25,e=(0,e))
    if lamp:
        d=(math.sin(ry),-.25,math.cos(ry));c=side(n)['t'];c=np.clip(np.array(c)*.0+np.array(avg(n)),.15,1);c=tuple(float(v) for v in(c/c.max()*.75+.25));area((x+d[0]*(t/2+.04),y,z+d[2]*(t/2+.04)),w*.9,h*.8,lamp,c,d);both and area((x-d[0]*(t/2+.04),y,z-d[2]*(t/2+.04)),w*.9,h*.8,lamp,c,(-d[0],d[1],-d[2]))
def steps(x0,x1,z0,z1,n,rise,m,ax='x',y0=0,dirn=1,nose=None):   # a flight; climbs towards +/- axis
    for i in range(n):
        if ax=='x':
            w=(x1-x0)/n;a=x0+i*w if dirn>0 else x1-(i+1)*w;bx(a,a+w+(.03 if dirn<0 else 0),y0,y0+(i+1)*rise,z0,z1,m,.008);nose and bx(a if dirn>0 else a+w-.05,a+.05 if dirn>0 else a+w,y0+(i+1)*rise-.002,y0+(i+1)*rise+.002,z0+.02,z1-.02,nose,0)
        else:
            w=(z1-z0)/n;a=z0+i*w if dirn>0 else z1-(i+1)*w;bx(x0,x1,y0,y0+(i+1)*rise,a,a+w,m,.008)
def aboard(n,x,z,ry,w=.5):   # folding board on the pavement
    h=w/PR[n][4]
    with at(x,0,z,ry):
        for s in(0,pi):
            with at(0,.06,0,s,1,-.16):box(w+.06,h+.08,.02,M('wood',0x3a2a1c,.5),0,h/2+.02,.10,.004);pic(n,w,h,0,h/2+.02,.1115,rough=.4)
def tree(x,y,z,h,seed,cs=(0x4a5a2c,0x5c6a34,0x3c4c26),r=1.0,tr=.10,n=1000,dens=1.,pine=0):
    """trunk, limbs and a crown of small leaf cards"""
    rr=random.Random(seed);bk=M('wood',0x4a382a,.9);L=[M('clot',c,.9) for c in cs];tp=np.array([x+rr.uniform(-.2,.2),y+h*.52,z+rr.uniform(-.2,.2)]);tube([(x,y-.05,z),(x+rr.uniform(-.08,.08),y+h*.26,z),tuple(tp)],[tr*1.25,tr,tr*.7],bk,9,4,False);E=[]
    for i in range(9):
        a=i*2.4+rr.uniform(-.3,.3);u=rr.uniform(.0,1);b=np.array([x,y+h*(.34+.18*u),z]);e=np.array([x+math.cos(a)*r*rr.uniform(.45,.85),y+h*(.55+.40*rr.random()),z+math.sin(a)*r*rr.uniform(.45,.85)]);tube([b,(b+e)/2+np.array([0,.12,0]),e],[tr*.45,tr*.28,tr*.1],bk,5,3,False);E.append(e)
    E.append(np.array([x,y+h*.92,z]))
    for i in range(int(n*dens)):
        e=E[rr.randrange(len(E))];a=rr.uniform(0,6.28);b=math.asin(rr.uniform(-1,1));q=(rr.random()**.5)*r*.52;p=e+np.array([math.cos(a)*math.cos(b)*q,math.sin(b)*q*(.42 if pine else .75),math.sin(a)*math.cos(b)*q])
        d=(math.cos(a)+rr.uniform(-.6,.6),rr.uniform(-.5,.4),math.sin(a)+rr.uniform(-.6,.6));s=rr.uniform(.10,.19) if not pine else rr.uniform(.16,.26);d=np.array(d);d/=np.linalg.norm(d);u=np.cross(d,(rr.uniform(-1,1),1,rr.uniform(-1,1)));u/=np.linalg.norm(u)+1e-9;w=s*(.55 if not pine else .5);P=np.array([p-u*w*.5,p+d*s*.55-u*w*.6,p+d*s,p+d*s*.55+u*w*.6,p+u*w*.5]);F=np.array([(0,1,3),(0,3,4),(1,2,3)]);nn=(p-np.array([x,y+h*.6,z]));nn/=np.linalg.norm(nn)+1e-9;Nn=np.tile(nn,(6,3,1));add(P,np.concatenate([F,F[:,::-1]]),L[rr.randrange(len(L))],N=Nn)
