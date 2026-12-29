# the building kit of the old town: walls with real openings, sash and lancet windows, oriels, doors, shop fronts, slate roofs, chimneys, lanterns, ivy
from krcom import *
from ednet import gy,depth
R_=random.Random(77);LAN=[];SMK=[];DOORS=[]   # lanterns and chimney pots, for the game
STO_=lambda c,r=.8:M('ashl',c,r);IRO=M('flat',0x17181a,.45,.5);IRR=M('flat',0x2a2320,.7,.3);TRM=M('conc',0x827d72,.82);TRMd=M('conc',0x55534f,.7);SLT=M('slat',0x4c525a,.55);SLT2=M('slat',0x43474c,.6);RDG=M('conc',0x3a3d42,.8);POTm=M('plas',0x9a5a3c,.8);POT2=M('plas',0xb09468,.8);LEDm=M('flat',0x50565c,.55,.2);DARK=M('flat',0x0b0c0e,.9);DOK=M('wood',0x3c2818,.55);BSS=M('stel',0xb08a48,.32,.9);COP=M('stel',0xb8673a,.28,.95)
_box=box
def box(w,h,d,m,x,y,z,b=.003,g=None,r=None):   # corners are only cut where an eye comes close
    p=lib.ST[-1]@np.array([x,y,z,1.])
    if min(w,h,d)<.03 or p[1]-gy(p[0],p[2])>3.4 or depth(p[0],p[2])<-1.2 and not INS[0]:b=0
    _box(w,h,d,m,x,y,z,b,g,r)
INS=[0]
GLA=E_(0xffb35a,0,7);GLB=E_(0xffc27a,0,5)
def W2(ry):return math.sin(ry),math.cos(ry)
def tri(P,m,U=None):
    P=np.array(P,float);t=TS[m['tex']];U=np.array([(p[0]/t,p[1]/t) for p in P]) if U is None else np.array(U);add(P,np.array([(0,1,2)]),m,U=U[None])
def wall(x0,x1,y0,y1,ops,m,z=0,s=1,uo=0,top=None):
    """a wall in the plane z with rectangular holes ops (x0,x1,y0,y1); top(x) = upper edge if it is not level"""
    xs=sorted({x0,x1,*[min(max(o[i],x0),x1) for o in ops for i in(0,1)]});P=[];F=[];U=[];t=TS[m['tex']]
    for a,b in zip(xs[:-1],xs[1:]):
        if b-a<1e-5:continue
        H=sorted([(o[2],o[3]) for o in ops if o[0]<b-1e-5 and o[1]>a+1e-5]);y=y0;S=[]
        for p,q in H:
            if p>y+1e-5:S.append((y,p))
            y=max(y,q)
        if y1>y+1e-5:S.append((y,y1))
        for p,q in S:
            n=len(P);P+=[(a,p,z),(b,p,z),(b,q,z),(a,q,z)];U+=[((X+uo)/t*(1),Y/t) for X,Y,_ in P[n:]];F+=([(n,n+1,n+2),(n,n+2,n+3)] if s>0 else [(n,n+2,n+1),(n,n+3,n+2)])
    if P:F=np.array(F);U=np.array(U);add(np.array(P),F,m,U=U[F])
def reveal(x0,x1,y0,y1,d,m,bot=1):
    for P in([(x0,y0,0),(x0,y0,-d),(x0,y1,-d),(x0,y1,0)],[(x1,y0,-d),(x1,y0,0),(x1,y1,0),(x1,y1,-d)],[(x0,y1,-d),(x1,y1,-d),(x1,y1,0),(x0,y1,0)],[(x0,y0,0),(x1,y0,0),(x1,y0,-d),(x0,y0,-d)])[:4 if bot else 3]:
        t=TS[m['tex']];v=abs(P[0][1]-P[2][1])>.01 and abs(P[0][0]-P[2][0])<1e-6;quad(P,m,[(p[2]/t,p[1]/t) if v else (p[0]/t,p[2]/t) for p in P])
def b0(x0,x1,y0,y1,z0,z1,m):box(x1-x0,y1-y0,z1-z0,m,(x0+x1)/2,(y0+y1)/2,(z0+z1)/2,0)
def litw(r=None):r=(r or R_).random();return .0 if r<.40 else .55 if r<.62 else .9
def glassp(x,y,w,h,z,lit,ry=0,k=None):
    k=R_.randrange(8) if k is None else k
    if lit:pic(f'w{k}',w,h,x,y,z,ry,rough=.12,e=(0,lit*1.15))
    else:pic(f'd{R_.randrange(2)}',w,h,x,y,z,ry,rough=.06)
def sash(x,y,w,h,tr,lit=None,nx=2,ny=2,sill=1,lint=1,st=None,box_=0):
    """centre x, sill height y"""
    st=st or TRM;lit=litw() if lit is None else lit;d=.17;a,b=x-w/2,x+w/2;reveal(a,b,y,y+h,d,st);glassp(x,y+h/2,w-.06,h-.06,-d+.012,lit);f=.05
    for q in((a,a+f,y,y+h),(b-f,b,y,y+h),(a,b,y,y+f+.02),(a,b,y+h-f,y+h),(a,b,y+h*.5-.022,y+h*.5+.022)):b0(*q,-d,-d+.07,tr)
    for i in range(1,nx):q=a+(b-a)*i/nx;b0(q-.011,q+.011,y,y+h,-d,-d+.045,tr)
    for i in range(1,ny*2):
        if i!=ny:q=y+h*i/(ny*2);b0(a,b,q-.010,q+.010,-d,-d+.045,tr)
    sill and box(w+.22,.085,.17,st,x,y-.042,.045,.008);lint and box(w+.34,.20,.05,st,x,y+h+.10,.010,.008)
    if lit and h>.9:area((x,y+h*.55,.10),w*.8,h*.7,3.2*lit,(1,.66,.34),(0,-.25,1))
    if box_:flowerbox(x,y-.02,w*.95)
LFs=[M('clot',c,.9) for c in(0x3c5230,0x4c6238,0x2f4428,0x5c6a3a)];FLs=[M('clot',c,.8) for c in(0xb8483a,0xe8d8c8,0x8a5a9a,0xd89a3a,0xc86a7a)]
def leaves(C,n,sx,sy,sz,s0=.035,s1=.07,ms=LFs,rr=R_,fr=None,dn=0):
    P=[];N=[];F=[];ix={i:[] for i in range(len(ms))}
    for i in range(n):
        p=np.array([C[0]+rr.gauss(0,.5)*sx,C[1]+rr.gauss(0,.5)*sy,C[2]+rr.gauss(0,.5)*sz]);d=np.array([rr.gauss(0,1),rr.gauss(0,.8)-dn,rr.gauss(0,1)+(fr or 0)]);d/=np.linalg.norm(d)+1e-9;u=np.cross(d,(rr.gauss(0,1),.4,rr.gauss(0,1)));u/=np.linalg.norm(u)+1e-9;v=np.cross(d,u);s=rr.uniform(s0,s1);k=len(P);P+=[p-u*s,p+v*s*.6,p+u*s,p-v*s*.6];ix[rr.randrange(len(ms))].append((k,d))
    P=np.array(P)
    for j,L in ix.items():
        if not L:continue
        f=[];nn=[]
        for k,d in L:f+=[(k,k+1,k+2),(k,k+2,k+3),(k,k+2,k+1),(k,k+3,k+2)];nn+=[d]*4
        nn=np.array(nn);nn=nn*np.array([1,.6,1])+np.array([0,.6,.2]);nn/=np.linalg.norm(nn,axis=1,keepdims=True);add(P,np.array(f),ms[j],N=np.repeat(nn[:,None],3,1))
def flowerbox(x,y,w,z=.13):
    box(w,.16,.20,DOK,x,y-.02,z,.008);[box(.03,.14,.16,IRO,x+q*w*.36,y-.13,z-.03,0) for q in(-1,1)];leaves((x,y+.13,z+.02),int(60*w),w*.80,.16,.16,.03,.06);c=[FLs[R_.randrange(5)]];leaves((x,y+.18,z+.05),int(26*w),w*.8,.16,.18,.022,.036,c)
def disc(n,r,x,y,z,rough=.25,e=None,k=26):   # a round dial cut out of its square picture
    u=PR[n];P=[(x,y,z)];U=[((u[0]+u[2])/2,(u[1]+u[3])/2)]
    for i in range(k+1):a=i/k*2*pi;P.append((x+math.cos(a)*r,y+math.sin(a)*r,z));U.append((U[0][0]+math.cos(a)*(u[2]-u[0])*.482,U[0][1]+math.sin(a)*(u[3]-u[1])*.482))
    F=np.array([(0,i,i+1) for i in range(1,k+1)]);add(np.array(P),F,M('prt',None,rough,0,e),U=np.array(U)[F])
def ivy(x0,x1,y0,y1,n,z=.03,seed=1,bias=1):
    """climbs from the ground; thins out upwards"""
    rr=random.Random(seed);P=[];ix={i:[] for i in range(4)};x=(x0+x1)/2
    for s in range(5):
        a=x0+(x1-x0)*rr.random();pts=[(a,y0,z)];yy=y0
        while yy<y1*.9+y0*.1:yy+=.5;a=min(x1,max(x0,a+rr.uniform(-.25,.25)));pts.append((a,yy,z))
        len(pts)>2 and tube(pts,[.014,.004],M('wood',0x4a3a2c,.9),4,2,False)
    cl=[(rr.uniform(x0,x1),y0+(y1-y0)*rr.random()**1.25,rr.uniform(.25,.6)) for _ in range(max(6,int((x1-x0)*(y1-y0)*1.3)))]
    for i in range(n):
        c=cl[rr.randrange(len(cl))];p=np.array([min(x1,max(x0,c[0]+rr.gauss(0,.5)*c[2])),max(y0,c[1]+rr.gauss(0,.5)*c[2]*1.2),z+abs(rr.gauss(0,.045))]);d=np.array([rr.gauss(0,.45),rr.gauss(.25,.4),1]);d/=np.linalg.norm(d);u=np.cross(d,(rr.uniform(-.6,.6),1,0));u/=np.linalg.norm(u);v=np.cross(d,u);s=rr.uniform(.045,.085);k=len(P);P+=[p-u*s,p+v*s*.75,p+u*s,p-v*s*.9];ix[rr.randrange(4)].append((k,d))
    P=np.array(P)
    for j,L in ix.items():f=np.array([t for k,d in L for t in((k,k+1,k+2),(k,k+2,k+3))]);f=f[:,::-1];nn=np.array([d for k,d in L for _ in(0,1)]);T_=P[f];g_=np.cross(T_[:,1]-T_[:,0],T_[:,2]-T_[:,0]);fl_=(g_*nn).sum(1)<0;f[fl_]=f[fl_][:,::-1];add(P,f,LFs[j],N=np.repeat(nn[:,None],3,1))
def world(p):q=ST[-1]@np.array([*p,1.]);return tuple(float(v) for v in q[:3])
import lib;ST=lib.ST
def L_point(p,r,e,c):point(world(p),r,e,c)
_ar=area
def area(p,w,h,e,c=(1,1,1),d=(0,-1,0),k=0,s=pi):   # in the frame of the building it belongs to
    q=lib.ST[-1];_ar(world(p),w,h,e,c,tuple(float(v) for v in q[:3,:3]@np.array(d,float)),k,s)
def lbody(x,y,z,s=1.,e=1.):
    """the lantern itself, four panes; (x,y,z) = middle of the glass"""
    h=.17*s;lathe([(.055*s,-h),(.095*s,h)],dict(GLA),x,y,z,4,(0,pi/4,0),ang=10);cyl(.06*s,.05*s,.03*s,IRO,x,y-h-.012*s,z,4,0,r=(0,pi/4,0));lathe([(.125*s,h),(.105*s,h+.03*s),(.05*s,h+.12*s),(.03*s,h+.17*s),(.012*s,h+.18*s),(.018*s,h+.21*s),(0,h+.24*s)],IRO,x,y,z,4,(0,pi/4,0),ang=20)
    for i in range(4):a=pi/2*i;u,v=math.sin(a+pi/4),math.cos(a+pi/4);tube([(x+u*.058*s,y-h,z+v*.058*s),(x+u*.101*s,y+h,z+v*.101*s)],.007*s,IRO,4,1,False)
def lantern_w(x,y,out=.38,s=1.05,e=34):   # on a wall, hung from a scrolled bracket
    tube([(x,y+.62*s,.0),(x,y+.62*s,out*.7),(x,y+.56*s,out)],.013,IRO,6,3);tube([(x,y+.22*s,.0),(x,y+.36*s,out*.35),(x,y+.60*s,out*.55)],.010,IRO,6,3);box(.07,.55*s,.02,IRO,x,y+.42*s,.012,.004);tube([(x,y+.57*s,out),(x,y+.40*s,out)],.006,IRO,4,1,False);lbody(x,y,out,s);L_point((x,y,out),.05,e,(1,.60,.27));LAN.append(world((x,y,out))+(s,))
def lamppost(x,z,y0,e=80,H=3.1):
    lathe([(0,0),(.17,0),(.17,.10),(.12,.16),(.11,.50),(.07,.58),(.055,.9),(.042,H-.5),(.06,H-.46),(.035,H-.4),(.03,H-.24)],IRO,x,y0,z,12);tube([(x-.26,y0+H-.62,z),(x+.26,y0+H-.62,z)],.013,IRO,6,1);lbody(x,y0+H,z,1.55);L_point((x,y0+H,z),.07,e,(1,.60,.27));LAN.append((x,y0+H,z,1.55))
def hangsign(n,x,y,s=.62,out=.62):
    tube([(x,y+.46,0),(x,y+.46,out+.32)],.013,IRO,6,1);tube([(x,y+.10,0),(x,y+.28,out*.35),(x,y+.45,out*.8)],.010,IRO,6,3);[tube([(x,y+.46,out+q*s*.32),(x,y+.36,out+q*s*.32)],.004,IRO,4,1,False) for q in(-1,1)];h=s/PR[n][4]
    with at(x,y+.36-h/2,out,pi/2):box(s+.05,h+.05,.045,IRO,0,0,0,.008);pic(n,s,h,0,0,.0245,rough=.5);pic(n,s,h,0,0,-.0245,pi,rough=.5)
    area((x+.25,y+.48,out),.3,.05,1.6,(1,.7,.4),(-.6,-1,0)) if 0 else None
def door(x,yg,w,h,c,arch=0,lit=.8,num=None,lan=1,steps_=1,yl=None):
    """yg = threshold; steps go down to the street"""
    DOORS.append(world((x,yg,0)));a,b=x-w/2,x+w/2;d=.30;reveal(a,b,yg,yg+h+(.0 if arch else .42),d,TRM,0);m=M('wood',c,.5)
    n=5
    for i in range(n):box(w/n-.012,h,.05,m,a+w*(i+.5)/n,yg+h/2,-d+.03,.006,'y')
    if not arch:b0(a,b,yg+h,yg+h+.06,-d,-d+.08,m);glassp(x,yg+h+.23,w-.06,.30,-d+.03,lit,k=5);[b0(x+q*w/6-.01,x+q*w/6+.01,yg+h+.06,yg+h+.42,-d,-d+.06,m) for q in(-1,1)]
    for y in(.32,h-.42):box(w*.72,.055,.012,IRO,a+w*.38,yg+y,-d+.062,.003);cyl(.045,.045,.012,IRO,a+w*.76,yg+y,-d+.062,10,0,r=(pi/2,0,0))
    tube([(b-.14+math.sin(t)*.05,yg+1.02+math.cos(t)*.05,-d+.085) for t in np.linspace(0,6.283,13)],.008,BSS,5,1,False);cyl(.028,.028,.03,BSS,b-.14,yg+1.07,-d+.07,10,.004,r=(pi/2,0,0));num is not None and pic(f'nm{num%6}',.17,0,x,yg+h*.74,-d+.0625,rough=.3)
    box(w*.30,.045,.012,BSS,x,yg+h*.52,-d+.061,.004)
    for q in(-1,1):   # dressed jambs
        for i in range(int((h+.3)/.32)):l=.30 if i%2 else .18;box(l,.30,.045,TRM,x+q*(w/2+l/2),yg+.16+i*.32,.012,.01)
    if not arch:box(w+.62,.24,.07,TRM,x,yg+h+.42+.12,.02,.012);box(w+.72,.06,.18,TRM,x,yg+h+.42+.27,.07,.01)
    if steps_:
        yl=yg-.16 if yl is None else yl;n=max(1,round((yg-yl)/.17));r=(yg-yl)/n if n else .1
        for i in range(n):box(w+.30+.16*(n-1-i),r+.2,.26*(n-i)+.30-.02*i,TRMd,x,yl+(i+1)*r-(r+.2)/2,.13*(n-i)-.15,.015)
    lan and lantern_w(x+(w/2+.38)*(1 if lan>0 else -1),yg+h-.10)
def pointed(x,y,w,h,r=1.0):   # pointed arch outline from left spring over the top to the right spring; h = full height
    s=h-w*.9;L=[];R=w*r
    for t in np.linspace(0,1,7):a=t*math.acos(1-.5/r);L.append((x-w/2+R-R*math.cos(a),y+s+R*math.sin(a)))
    k=(h-s)/(L[-1][1]-y-s);L=[(p,y+s+(q-y-s)*k) for p,q in L];return L+[(2*x-p,q) for p,q in L[-2::-1]]
def arch_fill(x,y,w,h,m,d,rm,back=None):
    """closes the corners of the hole x±w/2, y..y+h above a pointed arch, its curved reveal of depth d"""
    A=pointed(x,y,w,h);t=TS[m['tex']];n=len(A)//2
    for s,C,I in((1,(x-w/2,y+h),A[:n+1]),(-1,(x+w/2,y+h),A[n:][::-1])):
        for p,q in zip(I[:-1],I[1:]):P=[(C[0],C[1],0),(p[0],p[1],0),(q[0],q[1],0)];P=P if s>0 else P[::-1];tri(P,m)
    for p,q in zip(A[:-1],A[1:]):t=TS[rm['tex']];quad([(p[0],p[1],-d),(q[0],q[1],-d),(q[0],q[1],0),(p[0],p[1],0)],rm)
    if back:
        P=np.array([(x-w/2,y,-d+.01),(x+w/2,y,-d+.01)]+[(p,q,-d+.01) for p,q in A[::-1]]);u=PR[back] if isinstance(back,str) else None;F=np.array([(0,i,i+1) for i in range(1,len(P)-1)]);return P,F
def lancet(x,y,w,h,m,lit=1.1,st=None,hood=1,tr=1):
    st=st or TRM;d=.24;P,F=arch_fill(x,y,w,h,m,d,st,'gw');reveal(x-w/2,x+w/2,y,y+h-w*.9,d,st);u=PR['gw'];U=np.stack([u[0]+(u[2]-u[0])*(P[:,0]-x+w/2)/w,u[1]+(u[3]-u[1])*(P[:,1]-y)/h],1);add(P,F,M('prt',None,.2,0,(0,lit)),U=U[F])
    if tr:b0(x-.025,x+.025,y,y+h*.97,-d,-d+.09,st)
    A=pointed(x,y,w+.18,h+.10);hood and tube([(p,q,.015) for p,q in A],.045,st,5,1);box(w+.24,.10,.20,st,x,y-.05,.05,.01);area((x,y+h*.5,.12),w*.8,h*.7,7,(1,.62,.36),(0,-.35,1))
def oriel(x,y,w,h,tr,out=.52,lit=.9,roof=1,n=3):
    """wooden bay hung on the wall, bottom at y"""
    s=w*.20;Pf=[(-w/2,0),(-w/2+s,out),(w/2-s,out),(w/2,0)];p2=mix_(tr,.8)
    loft_poly([(q[0]*.55,q[1]*.25) for q in Pf],[(q[0],q[1]) for q in Pf],x,y-.42,y,tr);rng=lambda z0,z1,k=1.:loft_poly([(q[0]*k,q[1]*k) for q in Pf],[(q[0]*k,q[1]*k) for q in Pf],x,z0,z1,tr,1)
    rng(y,y+.55);rng(y-.02,y+.06,1.07);rng(y+.50,y+.58,1.05);rng(y+h-.20,y+h);rng(y+h-.05,y+h+.08,1.10)
    for i in range(3):
        a,b=np.array(Pf[i]),np.array(Pf[i+1]);L=np.linalg.norm(b-a);c=(a+b)/2;ry=math.atan2(-(b-a)[1],(b-a)[0]);wh=h-.78
        with at(x+c[0],y+.58,c[1],ry):
            k=n if i==1 else 1;W=L-.10
            for j in range(k):cx=-W/2+W*(j+.5)/k;glassp(cx,wh/2,W/k-.04,wh,.004,lit,k=(j*2+i)%8)
            for j in range(k+1):q=-W/2+W*j/k;b0(q-.035,q+.035,0,wh,-.02,.035,tr)
            for j in range(k):[b0(-W/2+W*(j+.5)/k-.010,-W/2+W*(j+.5)/k+.010,0,wh,0,.022,tr)]
            [b0(-W/2,W/2,wh*q-.011,wh*q+.011,0,.022,tr) for q in(.25,.5,.75)]
            for j in range(k):q=-W/2+W*(j+.5)/k;box(W/k-.12,.32,.02,p2,q,-.28,.012,.006)
    if roof:loft_poly([(q[0]*1.10,q[1]*1.12) for q in Pf],[(q[0]*.72,q[1]*.05) for q in Pf],x,y+h+.08,y+h+.62,SLT)
    if lit:area((x,y+h*.55,out+.10),w*.6,h*.4,7*lit,(1,.66,.34),(0,-.35,1))
def mix_(m,k):return dict(m,t=m['t']*k)
def loft_poly(A,B,x,y0,y1,m,cap=0):
    n=len(A);V=[(x+p,y0,q) for p,q in A]+[(x+p,y1,q) for p,q in B];F=[]
    for i in range(n-1):F+=[(i,i+1,n+i+1),(i,n+i+1,n+i)]
    F+=[(0,i+1,i) for i in range(1,n-1)]+[(n,n+i,n+i+1) for i in range(1,n-1)];V=np.array(V,float);F=np.array(F);f=V[F];g=np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0]);c=f.mean(1)-V.mean(0);fl_=(g*c).sum(1)<0;F[fl_]=F[fl_][:,::-1]
    t=TS[m['tex']];f=V[F];g=np.abs(np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0]));U=np.where((g[:,1]>g[:,0]+g[:,2])[:,None,None],f[...,[0,2]],np.stack([f[...,0]+f[...,2],f[...,1]*1.25],-1))/t;add(V,F,m,U=U,ang=25)
def roofq(E0,E1,T0,T1,m,sag=.0,n=6,nv=3,ov=0):
    """one pitch: eave E0-E1, ridge T0-T1 (seen from outside E0 left)"""
    E0,E1,T0,T1=[np.array(v,float) for v in(E0,E1,T0,T1)];L=np.linalg.norm(E1-E0);S=np.linalg.norm((T0+T1-E0-E1)/2);t=TS[m['tex']];o=R_.random();V=[];U=[]
    for j in range(nv+1):
        for i in range(n+1):u,v=i/n,j/nv;a=E0+(E1-E0)*u;b=T0+(T1-T0)*u;p=a+(b-a)*v;p[1]-=sag*math.sin(pi*u)*(.3+.7*v)+.03*math.sin(u*9+o*7)*v*(1 if sag else 0);V.append(p);wu=np.linalg.norm(a+(b-a)*v-(E0+(T0-E0)*v));U.append(((wu+np.dot(T0-E0,(E1-E0)/max(L,1e-6))*v)/t+o,v*S/t))
    F=[]
    for j in range(nv):
        for i in range(n):a=j*(n+1)+i;F+=[(a,a+1,a+n+2),(a,a+n+2,a+n+1)]
    F=np.array(F);U=np.array(U);add(V,F,m,U=U[F],ang=70)
def chimney(x,y0,y1,z,w,d,m,n=2,smoke=0):
    b0(x-w/2,x+w/2,y0,y1,z-d/2,z+d/2,m);box(w+.12,.10,d+.12,TRMd,x,y1-.18,z,.01);box(w+.16,.12,d+.16,TRMd,x,y1+.02,z,.012);a=w>d
    for i in range(n):
        q=(i+.5)/n-.5;X,Z=(x+q*w*.85,z) if a else (x,z+q*d*.85);h=R_.uniform(.28,.52);lathe([(.10,0),(.085,h*.8),(.105,h*.85),(.105,h),(.07,h),(.07,h*.6)],R_.choice([POTm,POTm,POT2]),X,y1+.07,Z,8);smoke and i==0 and SMK.append(world((X,y1+.1+h,Z)))
def gutter(x0,x1,y,z,xd=None,yb=0,m=None):   # and its down-pipe
    m=m or IRO;tube([(x0,y,z),(x1,y,z)],.05,m,6,1);xd is not None and (tube([(xd,y,z),(xd,y-.28,.07),(xd,yb,.07)],.038,m,6,1),[box(.13,.05,.05,m,xd,q,.05,.004) for q in np.arange(yb+.6,y-.4,1.7)])
def crow(x0,y0,x1,y1,z,m,th=.30,n=None):   # stepped gable edge rising from (x0,y0) to (x1,y1)
    n=n or max(3,round(abs(y1-y0)/.34));w=(x1-x0)/n;h=(y1-y0)/n
    for i in range(n):a=x0+w*i;q=y0+h*(i+1);c=(a+a+w)/2;hh=h+.32;box(abs(w)+.04,hh,th,m,c,q+.10-hh/2,z,.01);box(abs(w)+.10,.06,th+.08,TRMd,c,q+.13,z,.008)
def finial(x,y,z,s=1.):lathe([(.05*s,0),(.03*s,.12*s),(.07*s,.20*s),(.02*s,.28*s),(.012*s,.62*s),(0,.66*s)],IRO,x,y,z,8)
def turret(x,y0,y1,z,r,m,hc=2.4,win=1,lit=.9):
    lathe([(.05,y0-r*1.2),(r*.5,y0-r*.75),(r*.62,y0-r*.7),(r*.85,y0-.10),(r+.06,y0-.05),(r+.06,y0+.04),(r,y0+.05)],TRM,x,0,z,14,ang=30);lathe([(r,y0+.05),(r,y1)],m,x,0,z,16);lathe([(r,y1),(r+.10,y1+.03),(r+.12,y1+.12),(r+.02,y1+.13)],TRM,x,0,z,16);lathe([(r+.20,y1+.08),(r*.62,y1+.08+hc*.42),(r*.25,y1+hc*.80),(.02,y1+hc+.08)],SLT2,x,0,z,14,ang=50);finial(x,y1+hc,z,1.)
    if win:
        for a in((-.55,.55) if win>1 else (0,)):
            s,c=math.sin(a),math.cos(a)
            with at(x+s*(r-.02),(y0+y1)/2-.05,z+c*(r-.02),a):hh=min(1.2,(y1-y0)*.62);box(.50,hh+.16,.06,TRM,0,0,.02,.01);glassp(0,0,.34,hh,.054,lit);b0(-.01,.01,-hh/2,hh/2,.05,.07,IRR);b0(-.17,.17,-.01,.01,.05,.07,IRR)
        lit and area((x,(y0+y1)/2,z+r+.12),.5,.8,5*lit,(1,.66,.34),(0,-.3,1))
def dormer(x,y,z,w,h,tr,dp=1.3,lit=None):   # sits on a pitch facing +z; y = sill
    lit=litw() if lit is None else lit;b0(x-w/2,x+w/2,y-.1,y+h,z-dp,z-.02,mix_(tr,.9));glassp(x,y+h/2+.04,w-.22,h-.18,z+.004,lit);[b0(*q,z-.03,z+.05,tr) for q in((x-w/2,x-w/2+.10,y-.02,y+h),(x+w/2-.10,x+w/2,y-.02,y+h),(x-w/2,x+w/2,y-.06,y+.06),(x-w/2,x+w/2,y+h-.06,y+h+.06),(x-.02,x+.02,y,y+h),(x-w/2,x+w/2,y+h*.5-.018,y+h*.5+.018))]
    r=w*.62;tri([(x-w/2-.02,y+h+.04,z+.02),(x+w/2+.02,y+h+.04,z+.02),(x,y+h+r,z+.02)],tr)
    for q in(-1,1):
        A=(x+q*(w/2+.12),y+h-.04,z+.16);B=(x+q*(w/2+.12),y+h-.04,z-dp-.4);C=(x,y+h+r+.05,z+.16);D_=(x,y+h+r+.05,z-dp-.4);roofq(*((B,A,D_,C) if q<0 else (A,B,C,D_)),SLT,0,1,1)
        tube([A,C],.035,tr,4,1)
def barrel(x,y,z,s=1.,lie=0,ry=0):
    m=M('wood',R_.choice([0x5a4028,0x4c3622,0x6a4c30]),.6);P=[(0,0),(.23,0),(.25,.02),(.30,.24),(.315,.42),(.30,.60),(.25,.82),(.235,.84),(.22,.81),(0,.81)]
    with at(x,y+(.31*s if lie else 0),z,ry,s,pi/2 if lie else 0):lathe(P,m,0,0,0,14);[lathe([(r+.004,h-.025),(r+.010,h-.025),(r+.010,h+.025),(r+.004,h+.025)],IRR,0,0,0,14) for r,h in((.262,.08),(.295,.24),(.297,.62),(.262,.78))]
def crate_(x,y,z,w=.5,h=.34,d=.38,ry=0,fill_=None):
    m=M('wood',R_.choice([0x7a5c3c,0x6a4e34,0x8a6a46]),.7)
    with at(x,y,z,ry):
        [box(w,h/3-.012,.018,m,0,h*(i+.5)/3,q*(d/2-.009),.003,'x') for i in range(3) for q in(-1,1)];[box(.018,h/3-.012,d-.04,m,q*(w/2-.009),h*(i+.5)/3,0,.003,'z') for i in range(3) for q in(-1,1)];box(w-.03,.02,d-.03,m,0,.012,0,0);[box(.04,h,.03,m,q*(w/2-.03),h/2,r*(d/2+.006),.003) for q in(-1,1) for r in(-1,1)]
        if fill_ is not None:b0(-w/2+.03,w/2-.03,h*.5,h*.62,-d/2+.03,d/2-.03,DARK);[blob(.045,M('flat',fill_,.35),R_.uniform(-w/2+.07,w/2-.07),h*.72+R_.uniform(0,.05),R_.uniform(-d/2+.07,d/2-.07),(1,.95,1),i,.10,7,5) for i in range(16)]
def rail(P,h=.95,m=None,st=.14,cap=1):   # iron railings through points
    m=m or IRO
    for a,b in zip(P[:-1],P[1:]):
        a,b=np.array(a,float),np.array(b,float);L=np.hypot(b[0]-a[0],b[2]-a[2]);n=max(1,int(L/st));u=np.array([0,1.,0]);tube([a+u*h,b+u*h],.016,m,6,1);tube([a+u*.12,b+u*.12],.011,m,4,1);tube([a+u*(h-.12),b+u*(h-.12)],.009,m,4,1)
        for i in range(n+1):p=a+(b-a)*i/n;big=i%8==0;tube([p,p+u*(h+(.10 if big else .02))],.016 if big else .008,m,5 if big else 4,1,False);big and cyl(0.0,.026,.07,m,p[0],p[1]+h+.13,p[2],6,0)
