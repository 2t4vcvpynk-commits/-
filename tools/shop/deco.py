# shared by the salon, the clothes shop and the ramen shop
from base import *
CON=M('conc',0xb9b5ae,.55);PLA=M('plas',0xe9e3d8,.95);OAK=M('hino',0xc7a273,.42);WAL_=M('wood',0x5e4029,.42);LEA=M('leat',0x2a2624,.42);LEAt=M('leat',0x8a5a36,.45);BRA=M('stel',0xc09a5a,.28,.95);BKM=M('flat',0x19191a,.5,.3);MIR=M('flat',0xe8ecec,.03,1);STN=M('ston',0xdcd6cb,.3)
LG1=[M('flat',c,.45) for c in(0x3c5a30,0x4a6b38,0x33502c)];LG2=[M('flat',c,.5) for c in(0x6b7f5a,0x7d9068,0x5c7050)]
def leafq(P,d,up,L,w,m,cup=.15):
    """one leaf from P along d"""
    d=np.array(d,float);d/=np.linalg.norm(d);s=np.cross(d,up);s/=np.linalg.norm(s)+1e-9;n=np.cross(s,d);P=np.array(P,float)
    V=[P,P+d*L*.45+s*w/2+n*w*cup,P+d*L*.45-n*w*cup*.6,P+d*L*.45-s*w/2+n*w*cup,P+d*L-n*L*.08];F=[(0,1,2),(0,2,3),(1,4,2),(2,4,3)];F=F+[f[::-1] for f in F];add(V,np.array(F),m,ang=20)
def plant(x,z,h=1.5,kind=0,seed=1,y=0,pot=None,r=.17):
    rr=random.Random(seed);ph=.34 if h>1 else h*.32;r=r if h>1 else h*.2;lathe([(r*.72,0),(r*.98,ph*.9),(r,ph),(r*.92,ph),(r*.9,ph*.86),(0,ph*.86)],pot or M('ston',0xcfc8bc,.6),x,y,z,18)
    if kind==0:   # olive / ficus: thin trunk, many small leaves
        T=[(x,y+ph*.8,z),(x+.03,y+h*.45,z-.02),(x-.02,y+h*.65,z+.02)];tube(T,.014,M('wood',0x6a5846,.8),6,3)
        for i in range(15):
            a=i*2.4;t=rr.uniform(.0,1);b=np.array([x-.0,y+h*(.5+.25*t),z]);e=b+np.array([math.cos(a)*h*.22,h*rr.uniform(.08,.24),math.sin(a)*h*.22])*rr.uniform(.7,1.2);tube([b,(b+e)/2+np.array([0,.03,0]),e],.004,M('wood',0x6a5846,.8),4,2,False)
            for k in range(14):q=b+(e-b)*(k/13*.85+.15);an=rr.uniform(0,6.28);leafq(q,(math.cos(an),rr.uniform(-.1,.7),math.sin(an)),(0,1,0),h*.055*rr.uniform(.7,1.2),h*.017,LG2[k%3])
    elif kind==1:   # big split leaves on long stalks
        for i in range(11):
            a=i*2.4+rr.uniform(-.3,.3);hh=h*rr.uniform(.55,1.0);o=h*rr.uniform(.16,.34);e=(x+math.cos(a)*o,y+hh,z+math.sin(a)*o);tube([(x,y+ph*.8,z),(x+math.cos(a)*o*.35,y+hh*.65,z+math.sin(a)*o*.35),e],.0055,LG1[1],5,3,False)
            L=h*.26;w=h*.21;d=np.array([math.cos(a),-.35,math.sin(a)]);d/=np.linalg.norm(d);s=np.cross(d,(0,1,0));s/=np.linalg.norm(s);n=np.cross(s,d);V=[];F=[]
            for j in range(9):
                v=j/8;ww=w*math.sin(pi*min(1,.10+v*.9))**.7*(1 if j%2 or j in(0,8) else .60);c=np.array(e)+d*L*v-n*L*.25*v*v;V+=[c-s*ww/1.7+n*ww*.12,c,c+s*ww/1.7+n*ww*.12]
            for j in range(8):q=j*3;F+=[(q,q+1,q+4),(q,q+4,q+3),(q+1,q+2,q+5),(q+1,q+5,q+4)]
            add(V,np.array(F+[f[::-1] for f in F]),LG1[i%3],ang=50)
    else:   # upright sword leaves
        for i in range(13):
            a=i*2.4;ro=r*.45*rr.random();hh=h*rr.uniform(.6,1)-ph*.8;leafq((x+math.cos(a)*ro,y+ph*.85,z+math.sin(a)*ro),(math.cos(a)*.14,1,math.sin(a)*.14),(math.sin(a),0,-math.cos(a)),hh,.055,LG1[i%3],.2)
def track(x0,z0,x1,z1,H,ps,e=18,c=(1,.86,.70),aim=None,drop=.10):
    """black rail with spot heads at fractions ps; aim = list of targets"""
    L=math.hypot(x1-x0,z1-z0);ry=-math.atan2(z1-z0,x1-x0);box(L,.03,.035,BKM,(x0+x1)/2,H-drop,(z0+z1)/2,.002,r=(0,ry,0));[cyl(.006,.006,drop,BKM,x0+(x1-x0)*t,H-drop/2,z0+(z1-z0)*t,6,0) for t in(.08,.92)] if drop>.03 else None
    for i,t in enumerate(ps):
        x,z=x0+(x1-x0)*t,z0+(z1-z0)*t;tg=np.array(aim[i] if aim else (x,0,z),float);p=np.array([x,H-drop-.09,z]);d=tg-p;d/=np.linalg.norm(d);cyl(.007,.007,.05,BKM,x,H-drop-.035,z,6,0);a=p-d*.05;b=p+d*.07;tube([a,b],.034,BKM,10,1);cyl(.029,.029,.004,E_(0xfff0d8,0,9),*(b+d*.002),10,0,r=(math.acos(max(-1,min(1,d[1]))),math.atan2(d[0],d[2]),0) if abs(d[1])<.999 else None);area(tuple(b+d*.02),.05,.05,e,c,tuple(d),0,1.15)
def books(n,x,y,z,w,h,ry=0,d=.16):   # a row of spines
    with at(x,y,z,ry):box(w,h*.93,d,M('flat',0xe8e2d4,.8),0,h*.465,-d/2-.002,0);pic(n,w,h,0,h/2,.0005,rough=.5)
def cos_(k,x,y,z,ry=0,s=1):   # bottles of hair care
    n=f'cos{k%8}';m=side(n,.35);r=[.03,.032,.019,.03,.038,.026,.024,.034][k%8]*s;h=[.17,.17,.11,.17,.055,.20,.13,.045][k%8]*s
    lathe([(r*.96,0),(r,.003),(r,h*.9),(r*.9,h*.97),(r*.4,h)],m,x,y,z,12);label(n,r+.0008,x,y+h*.12,z,h*.68,2.4,ry,7,.3)
    if k%8 in(0,1,3,6):cyl(.009,.011,.018,BLKg,x,y+h+.009,z,8,0);cyl(.004,.004,.02,BLKg,x,y+h+.025,z,6,0);box(.012,.008,.042,BLKg,x+math.sin(ry)*.012,y+h+.037,z+math.cos(ry)*.012,.002,r=(0,ry,0))
    elif k%8==2:cyl(.008,.008,.035,BLKg,x,y+h+.016,z,8,0)
    else:cyl(r*.92,r*.92,.022*s,BLKg if k%8!=4 else WPL,x,y+h+.008,z,12,.002)
def frame(n,w,x,y,z,ry,m=None,t=.022,mat=.0,rough=.25):
    u=PR[n];h=w/u[4]
    with at(x,y,z,ry):
        box(w+2*mat+2*t,h+2*mat+2*t,.018,m or BKM,0,0,.009,.002);mat and box(w+2*mat,h+2*mat,.002,WPL,0,0,.0185,0);pic(n,w,h,0,0,.0205,rough=rough)
