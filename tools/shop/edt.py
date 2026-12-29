# Aldenmoor, the old town on its hill: Raven Brae climbs from the south gate past the bookshop to Fountain Square, bends up and round to the Overlook and the old college; closes, steps and yards join them behind
from edlib import *
import edlib
from ednet import *
from edplan import shp
from shapely.geometry import Polygon,Point,LineString,MultiPoint;from shapely.ops import unary_union
rr=R_;CP=[M('cobb',c,r) for c,r in((0x565c63,.34),(0x5b5f64,.40))];FLG=M('ashl',0x5f6266,.45);KRB=M('ashl',0x4a4d50,.5);U_=unary_union([shp(q) for q in OUTS]).simplify(.04)
g_=lambda x,z:gy(x,z)
# ================================================================ the ground
def strip(P,m,hi,k,uv=0,inner=.35,edge=1):
    """cobbles along a chain; hi = areas that go over it"""
    P=np.array(P,float);S=[];ln_=0
    for a,b in zip(P[:-1],P[1:]):
        n=max(1,int(np.hypot(*(b-a)[:2])/.55))
        for i in range(n):S.append(a+(b-a)*i/n)
    S.append(P[-1]);S=np.array(S);T=np.gradient(S[:,:2],axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);NN=np.c_[-T[:,1],T[:,0]];d0=T[0];S=np.vstack([[*(S[0,:2]-d0*S[0,3]),*S[0,2:]],S,[*(S[-1,:2]+T[-1]*S[-1,3]),*S[-1,2:]]]);NN=np.vstack([NN[0],NN,NN[-1]]);nx=9;V=[];UV=[];al=0;t=TS['cobb']
    for j,(s,n) in enumerate(zip(S,NN)):
        if j:al+=np.hypot(*(s[:2]-S[j-1][:2]))
        for i in range(nx):q=(i/(nx-1)*2-1)*(s[3]+inner);x,z=s[0]+n[0]*q,s[1]+n[1]*q;V.append((x,g_(x,z)-k*.006,z));UV.append((q/t,al/t))
    F=[]
    for j in range(len(S)-1):
        for i in range(nx-1):
            a=j*nx+i;Q=[a,a+1,a+nx+1,a+nx]
            if hi is not None and all(hi.contains(Point(V[v][0],V[v][2])) for v in Q):continue
            F+=[(a,a+1,a+nx+1),(a,a+nx+1,a+nx)]
    F=np.array(F);V=np.array(V);UV=np.array(UV);f=V[F];g=np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0]);F[g[:,1]<0]=F[g[:,1]<0][:,::-1];add(V,F,m,U=UV[F],ang=70)
    if edge:   # flagstones and a gutter down both sides
        for sd in(-1,1):
            for w0,w1,m2,up in((.62,-.30,FLG,.022),(.72,.62,KRB,.010)):
                V=[];UV=[];F=[];al=0;k2=0
                for j,(s,n) in enumerate(zip(S[1:-1],NN[1:-1])):
                    if j:al+=np.hypot(*(s[:2]-S[j][:2]))
                    for w in(w0,w1):q=sd*(s[3]-w);x,z=s[0]+n[0]*q,s[1]+n[1]*q;V.append((x,g_(x,z)+up,z));UV.append((al/1.7,w/1.7))
                    if j and not(hi is not None and any(hi.buffer(-.12).contains(Point(v[0],v[2])) for v in V[-4:])) and all(depth(v[0],v[2],OUTS)<w0+.28 for v in V[-4:]) and np.dot(np.array(V[-2])[[0,2]]-np.array(V[-4])[[0,2]],T[j])>.05:a=len(V)-4;F+=[(a,a+1,a+3),(a,a+3,a+2)]
                if F:F=np.array(F);V=np.array(V);UV=np.array(UV);f=V[F];g=np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0]);F[g[:,1]<0]=F[g[:,1]<0][:,::-1];add(V,F,m2,U=UV[F],ang=60)
S_=lambda L:unary_union([shp(q) for q in L]).buffer(-.22);cs=lambda P:[(x,z,0,h) for x,z,y,h in P]
_sq,_ter,_mn,_up,_ea,_la=S_(SQ),S_(TER),S_(ln(MAIN)),S_(ln(UP)),S_(ln(EAST)),S_(ln(LANE))
with grp(0):
    # the square: rings of setts round the fountain
    def ring(r0,r1,m,cx=.5,cz=-5.0,k=0,cut=None):
        n=max(16,int(6.283*r1/.5));V=[];UV=[];F=[];t=TS['cobb'];rm=(r0+r1)/2;per=max(1,round(6.283*rm/t))
        for i in range(n+1):a=i/n*2*pi;[ (V.append((cx+math.cos(a)*r,g_(cx+math.cos(a)*r,cz+math.sin(a)*r)-k*.006,cz+math.sin(a)*r)),UV.append((i/n*per,r/t))) for r in(r0,r1)]
        for i in range(n):a=i*2;F+=[(a,a+1,a+3),(a,a+3,a+2)]
        F=np.array(F);V=np.array(V);f=V[F];g=np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0]);F[g[:,1]<0]=F[g[:,1]<0][:,::-1];add(V,F,m,U=np.array(UV)[F],ang=70)
    for i in range(6):ring(.9+i*.8,.9+(i+1)*.8+(.45 if i==5 else 0),CP[0]);
    ring(3.26,3.36,KRB,k=-2.5)
    strip(cs([(TER[0][1],TER[0][2],0,3.5),(TER[0][5],TER[0][6],0,3.5)]),CP[1],None,0,edge=0)
    strip(cs(MAIN),CP[0],_sq,1);strip(cs(UP),CP[0],unary_union([_sq,_ter]),2);strip(cs(LANE),CP[1],_up,3);strip(cs(EAST),CP[1],_mn,4,edge=0);strip(cs(ES2),CP[1],unary_union([_sq,_mn]),4,edge=0);strip(cs(WS2),CP[1],None,4,edge=0);strip(cs(WS4),CP[1],_ter,5,edge=0);strip(cs(CAT),CP[1],_mn,5,edge=0);strip(cs(CS2),CP[1],None,6,edge=0)
    c=POC[0];strip(cs([(c[1],c[2],0,c[4]),(c[5],c[6],0,c[8])]),CP[0],_up,3,edge=0)
    # setts under the setts, so that no seam opens where two streets meet
    if 1:
        V=[];UV=[];F=[];ix={};gs=.62;ar_=U_.buffer(.38);stp=unary_union([shp(q) for q in OUTS if q[0]=='s']).buffer(-.1)
        def vi(i,j):
            if (i,j) not in ix:x,z=i*gs,j*gs;ix[i,j]=len(V);V.append((x,g_(x,z)-.055,z));UV.append((x/2.4,z/2.4))
            return ix[i,j]
        for i in range(-34,56):
            for j in range(-58,60):
                b_=Polygon([(i*gs,j*gs),(i*gs+gs,j*gs),(i*gs+gs,j*gs+gs),(i*gs,j*gs+gs)])
                if ar_.intersects(b_) and not stp.intersects(b_):a,b,c,d=vi(i,j),vi(i+1,j),vi(i+1,j+1),vi(i,j+1);F+=[(a,c,b),(a,d,c)]
        F=np.array(F);add(np.array(V),F,CP[1],U=np.array(UV)[F],ang=70)
    # what lies under everything
    surf(lambda u,v:(-40+84*u,gy(-40+84*u,44-86*v,OUTS)-.75-min(6,.12*max(0,-depth(-40+84*u,44-86*v,OUTS))),44-86*v),44,46,M('conc',0x2e3130,.95),(84,86),ang=60)
    # flights of steps, hollowed by feet
    def flight(q,rl=1,n=None):
        _,x0,z0,y0,h0,x1,z1,y1,h1=q;L=math.hypot(x1-x0,z1-z0);ry=math.atan2(x1-x0,z1-z0);n=n or round((y1-y0)/.172);r=(y1-y0)/n;run=L/n
        with at(x0,0,z0,ry):
            for i in range(n):
                w=2*(h0+(h1-h0)*i/n)+.5;y=y0+(i+1)*r-r*.35;zc=run*(i+.5);m=[TRMd,FLG,KRB][rr.randrange(3)]
                def f(u,v,w=w,y=y,zc=zc):return((u-.5)*w,y-.022*math.exp(-((u-.5)*w/.42)**2),zc+run/2+.03-(run+.06)*v)
                surf(f,6,1,m,(w,run));quad([(-w/2,y-r-.10,zc-run/2-.03),(-w/2,y,zc-run/2-.03),(w/2,y,zc-run/2-.03),(w/2,y-r-.10,zc-run/2-.03)],m)
            if rl:
                X=(h0-.10)*rl;P=[(X,y0+(y1-y0)*t,L*t) for t in np.linspace(.02,.98,max(3,int(L/1.6)))];tube([(p[0],p[1]+.92,p[2]) for p in P],.022,IRO,8,1);[tube([p,(p[0],p[1]+.92,p[2])],.014,IRO,6,1,False) for p in P];tube([(P[0][0],P[0][1]+.92,P[0][2]),(X,P[0][1]+.88,-.10),(X,P[0][1]+.74,-.16)],.022,IRO,8,4)
    ST_Q=[q for q in OUTS if q[0]=='s'];[flight(q,s) for q,s in zip(ST_Q,(1,-1,1,-1,1))]
    # puddles where it is level
    PUD=M('flat',0x20262c,.045)
    for x,z,a,b,r in((1.4,27.6,.75,.42,.4),(-1.2,30.2,.5,.3,1.2),(3.4,-2.6,.62,.40,.8),(-2.4,-7.6,.70,.38,2.2),(9.6,15.6,.5,.34,.3),(-9.2,-28.8,.9,.45,.2),(-13.2,-26.2,.5,.3,1.),(-14.8,4.0,.42,.3,.6)):
        s,c=math.sin(r),math.cos(r);n=22;P=[(x,0,z)]+[(x+(c*math.cos(t)*a+s*math.sin(t)*b)*(1+.16*math.sin(3*t+x)),0,z+(-s*math.cos(t)*a+c*math.sin(t)*b)*(1+.12*math.cos(2*t))) for t in np.linspace(0,2*pi,n+1)];y=g_(x,z)+.0045;P=np.array(P);P[:,1]=y;F=np.array([(0,i+1,i) for i in range(1,n+1)]);add(P,F,PUD,N=np.tile(np.array([0,1.,0]),(n,3,1)))
# ================================================================ one house
STN=[('rubb',0x6b675e),('rubb',0x5d5e5e),('rubb',0x77705f),('rubb',0x50535a),('ashl',0x6f6c66),('ashl',0x5c5d60),('ashl',0x7c7566),('bric',0x6a4436),('bric',0x583c34),('plas',0x8e8878),('plas',0x6e7478),('plas',0x9a8a6c)]
WDC=[0x1c2b26,0x1a1f2a,0x3a1518,0x2c2016,0x23303a,0x40301c,0x1a1a1c,0x33402c]
GOOD=dict(ap=lambda x,y,z,i:jar(x,y,z,i),pp=lambda x,y,z,i:bk1(x,y,z,i),pb=lambda x,y,z,i:beerb(x,y,z,'sk0' if 'sk0' in PR else 'nm0',M('flat',[0x2a4a26,0x5a2e10,0x3a2a14][i%3],.08)),cd=lambda x,y,z,i:cand(x,y,z,i),hb=lambda x,y,z,i:jar(x,y,z,i+3),ct=lambda x,y,z,i:hatb(x,y,z,i),ch=lambda x,y,z,i:cyl(.11,.11,.09,M('flat',[0xd8a840,0xe8d49a,0x9a3a1a][i%3],.45),x,y+.045,z,14,.01),fd=lambda x,y,z,i:hatb(x,y,z,i))
def jar(x,y,z,i):r=.045+.012*(i%3);h=.13+.04*(i*7%3);lathe([(0,0),(r,0),(r,h*.78),(r*.7,h*.86),(r*.7,h*.90)],M('flat',[0x6a4a1a,0x2a4a3a,0x7a2a1a,0x3a3a5a,0x8a7a3a,0x4a2a3a][i%6],.08),x,y,z,9);cyl(r*.76,r*.76,.03,[BSS,DOK,COP][i%3],x,y+h*.94,z,9,.003);pic(f'nm{i%6}',.05,0,x,y+h*.42,z+r+.001) if i%2 else None
def bk1(x,y,z,i):c=[0x4a1c18,0x22301f,0x1c2838,0x5a4020,0x38203a][i%5];m=M('flat',c,.6);n=2+i%3;[box(.15-.01*(k%2),.028,.11,M('flat',[c,0x6a4a2a,0x2a2420][k%3],.6),x,y+.014+k*.029,z,0,r=(0,.2*math.sin(i*3+k),0)) for k in range(n)]
def cand(x,y,z,i):h=.10+.05*(i%4);cyl(.018,.020,h,M('flat',0xe8dcc0,.4),x,y+h/2+.012,z,8,.002);cyl(.05,.045,.012,BSS,x,y+.006,z,12,.002);i%2 or lathe([(0,0),(.007,.010),(.004,.026),(0,.036)],E_(0xffd080,0,9),x,y+h+.016,z,6)
def hatb(x,y,z,i):c=M('clot',[0x2a2c34,0x4a2a24,0x38402c,0x5a4a38][i%4],.9);lathe([(0,.0),(.15,.0),(.155,.01),(.085,.018),(.08,.10),(.05,.12),(0,.115)],c,x,y+.10,z,16);cyl(.02,.05,.10,DOK,x,y+.05,z,10,.004)
def shopfront(x,yg,w,h,n,kind,c,dside=1,open_=.8):
    """a timber front set in the wall; yg = pavement at its middle"""
    m=M('wood',c,.42);m2=mix_(m,1.5);a,b=x-w/2,x+w/2;dw=.92;dx=b-dw/2-.16 if dside>0 else a+dw/2+.16;wa,wb=(a+.14,b-dw-.30) if dside>0 else(a+dw+.30,b-.14);ty=yg+h;D_=.62;fb=min(g_e(a),g_e(b))-.3
    # pilasters, fascia with its name, cornice
    for q in(a+.07,b-.07,(wb+dx-dw/2)/2 if dside>0 else (wa+dx+dw/2)/2):b0(q-.08,q+.08,fb,ty,-.10,.10,m);box(.20,.10,.24,m2,q,ty-.05,.02,.01);box(.10,(ty-yg)*.7,.02,m2,q,yg+.55+(ty-yg)*.30,.105,.006)
    fw=w-.04;fh=min(.62,(fw-.1)/PR[n][4]);box(fw,fh+.10,.14,m,x,ty+fh/2+.04,.06,.012);pic(n,min(fw-.10,fh*PR[n][4]),0,x,ty+fh/2+.04,.133,rough=.42);box(fw+.16,.07,.30,m2,x,ty+fh+.13,.12,.015);roofq((a-.10,ty+fh+.17,.30),(b+.10,ty+fh+.17,.30),(a-.10,ty+fh+.30,.0),(b+.10,ty+fh+.30,.0),LEDm,0,1,1);[box(.12,fh+.12,.22,m2,q,ty+fh/2+.04,.10,.02) for q in(a+.02,b-.02)]
    for q in(-.3,.3):tube([(x+q*fw,ty+fh+.14,.26),(x+q*fw,ty+fh+.30,.42),(x+q*fw,ty+fh+.20,.56)],.010,BSS,5,3);lathe([(.06,0),(.055,.03),(.02,.06)],BSS,x+q*fw,ty+fh+.13,.56,10);area((x+q*fw,ty+fh+.12,.55),.10,.10,6,(1,.72,.42),(0,-.8,-.6),0,2.2)
    # the window: panelled below, small panes above, goods inside with a lamp
    sy=yg+.62;b0(wa,wb,fb,sy,-.06,.03,m);np_=max(1,round((wb-wa)/.7));[box((wb-wa)/np_-.12,.34,.02,m2,wa+(wb-wa)*(i+.5)/np_,yg+.33,.035,.008) for i in range(np_)];box(wb-wa+.05,.06,.18,m2,(wa+wb)/2,sy,.05,.01)
    b0(wa,wb,sy-.02,sy+.02,-D_,-.02,DOK);wall(wa,wb,sy,ty,[],M('plas',[0x6a4a30,0x4a4a38,0x5a3a34,0x3c4844][rr.randrange(4)],.9),-D_);wallZ(-D_,0,sy,ty,wa,1,DOK);wallZ(-D_,0,sy,ty,wb,-1,DOK);flat(wa,wb,-D_,0,ty-.01,-1,DOK)
    G=GOOD[kind];k=rr.randrange(9)
    for r,(yy,zz) in enumerate(((sy+.02,-.20),(sy+.02+(ty-sy)*.36,-D_+.17),(sy+.02+(ty-sy)*.66,-D_+.15))):
        if r:b0(wa+.02,wb-.02,yy-.022,yy,-D_+.02,-D_+.30,DOK)
        X=np.arange(wa+.16,wb-.10,.24 if kind not in('ct','fd') else .36);[G(q+rr.uniform(-.03,.03),yy,zz,k+i*3+r) for i,q in enumerate(X)]
    quad([(wa,sy,-.03),(wb,sy,-.03),(wb,ty,-.03),(wa,ty,-.03)],GLS);nx=max(2,round((wb-wa)/.42));[b0(wa+(wb-wa)*i/nx-.013,wa+(wb-wa)*i/nx+.013,sy,ty,-.05,.0,m) for i in range(1,nx)];[b0(wa,wb,sy+(ty-sy)*i/4-.012,sy+(ty-sy)*i/4+.012,-.05,.0,m) for i in range(1,4)]
    area(((wa+wb)/2,ty-.06,-D_*.5),(wb-wa)*.8,.18,26*open_,(1,.70,.38));area(((wa+wb)/2,(sy+ty)/2,.06),(wb-wa)*.8,.9,15*open_,(1,.66,.34),(0,-.35,1))
    # the door, half glass
    gd=g_e(dx)+.10;DOORS.append(world((dx,gd,0)));da,db=dx-dw/2,dx+dw/2;b0(da,db,gd,gd+.85,-.34,-.29,m);b0(da,db,gd+2.05,ty,-.34,-.29,m);[b0(q-.05,q+.05,gd,ty,-.34,-.28,m) for q in(da+.05,db-.05)];glassp(dx,gd+1.45,dw-.16,1.15,-.30,open_,k=5);[b0(dx+q*.13-.01,dx+q*.13+.01,gd+.85,gd+2.05,-.30,-.285,m) for q in(-1,1)];b0(da,db,gd+1.44,gd+1.46,-.30,-.285,m);box(dw-.24,.42,.02,m2,dx,gd+.46,-.285,.008);cyl(.03,.03,.05,BSS,dx-dw*.36*dside,gd+1.02,-.26,10,.006,r=(pi/2,0,0));pic('op',.24,0,dx,gd+1.72,-.283)
    wallZ(-.34,.0,gd-.2,ty,da,1,m);wallZ(-.34,.0,gd-.2,ty,db,-1,m);flat(da,db,-.34,0,ty-.005,-1,m);box(dw+.10,.30,.52,TRMd,dx,gd-.15,-.06,.015);b0(a,b,fb,yg-.02,-.34,-.33,DARK)
    return fh+.35
g_e=lambda x:0
FOOT=[]
def bld(cx,cz,ry,w,d,S):
    """front centre, facing ry. S: mat fl roof kind ... ; returns eave height"""
    global g_e
    s,c=W2(ry);ge=lambda u:g_(cx+c*u+s*.35,cz-s*u+c*.35);g_e=ge;gl,gr,gm=ge(-w/2),ge(w/2),ge(0);gmax=max(gl,gr,gm);gmin=min(gl,gr,gm);yb=gmin-.9;mt=S.get('mat') or STN[rr.randrange(len(STN))];m=M(mt[0],mt[1],.82);wc=S.get('wc',WDC[rr.randrange(8)]);tr=M('wood',S.get('tr',rr.choice([0xb8b2a2,0x2a2c2e,0xa89c84,0x3a3024,0xc4beb0,0x1c2b26])),.5);kind=S.get('k','h');fh0=S.get('h0',3.15);fhs=S.get('fh',[2.75,2.6,2.45,2.4]);nf=S['fl'];y1=gmax+fh0;ye=y1+sum(fhs[:nf-1]);st=S.get('st',TRM if rr.random()<.7 else TRMd);uo=rr.uniform(0,9)
    ops=[tuple(o) for o in S.get('ops',[])];late=[]
    with at(cx,0,cz,ry):
        # ground floor
        if kind=='h':
            dw=.95;ds=S.get('ds',rr.choice([-1,1]));dx=ds*(w/2-.95);gd=ge(dx)+.17;ar=rr.random()<.4;dh=2.12 if not ar else 2.3;ops.append((dx-dw/2,dx+dw/2,gd,gd+dh+(0 if ar else .42)));late.append(lambda:(arch_fill(dx,gd,dw,dh,m,.30,TRM) if ar else None,door(dx,gd,dw,dh,wc,1 if ar else 0,rr.choice([.7,.9,.5]),rr.randrange(6),-ds,1,gd-.17)))
            n=max(1,int((w-1.9)/1.35))
            for i in range(n):x=-ds*(w/2-(w-1.9)*(i+.5)/n-.15);y=max(ge(x-.4),ge(x+.4))+.95;h=1.35;ops.append((x-.45,x+.45,y,y+h));late.append(lambda x=x,y=y,h=h:sash(x,y,.9,h,tr,None,3,2,st=st,box_=rr.random()<.45))
        elif kind=='s':
            nm,gk=S['shop'];ds=S.get('ds',rr.choice([-1,1]));sw=min(w-.5,4.4);yg=(ge(-sw/2)+ge(sw/2))/2;hh=2.55;ops.append((-sw/2,sw/2,yb,yg+hh));late.append(lambda:shopfront(0,yg,sw,hh,nm,gk,wc,ds))
        elif kind=='b':   # a back or a side: hardly a window
            for i in range(max(0,int(w/2.4))):
                x=-w/2+w*(i+.5)/max(1,int(w/2.4));y=max(ge(x-.3),ge(x+.3))+1.75
                if rr.random()<.55:ops.append((x-.28,x+.28,y,y+.72));late.append(lambda x=x,y=y:(sash(x,y,.56,.72,tr,rr.choice([0,.8,.8]),2,1,st=st),[b0(x+q*.12-.009,x+q*.12+.009,y-.02,y+.74,.03,.05,IRO) for q in(-2,-1,0,1,2)]))
        # floors above
        y=y1;ori=S.get('ori',rr.random()<.34 and w>3.3 and nf>1 and kind!='b')
        for f in range(nf-1):
            H=fhs[f];nw=S.get('nw') or max(1,round(w/(1.45 if kind!='b' else 2.6)));wh=min(1.62-.12*f,H-.95);ww=min(.92,w/nw-.5)
            if ori and f==0:late.append(lambda y=y,H=H:oriel(0,y+.45,min(2.3,w*.62),H-.75,M('wood',wc,.45),lit=rr.choice([.8,1.,.9]),n=3));X=[q for q in(-w/2+.62,w/2-.62) if w>4.2];ww=.62
            else:X=[-w/2+w*(i+.5)/nw for i in range(nw)]
            for x in X:
                if kind=='b' and rr.random()<.35:continue
                ops.append((x-ww/2,x+ww/2,y+.72,y+.72+wh));late.append(lambda x=x,y=y,wh=wh,ww=ww:sash(x,y+.72,ww,wh,tr,None,2 if ww<.7 else 3,2,st=st,box_=rr.random()<.12))
            if S.get('band',mt[0]!='rubb'):box(w+.06,.11,.09,st,0,y+.06,.02,.01)
            y+=H
        wall(-w/2,w/2,yb,ye,ops,m,0,1,uo);[f() for f in late]
        if S.get('fn'):S['fn'](m,ge,gmax,y1,ye)
        for x,sg in((-w/2,-1),(w/2,1)):wallZ(-d,0,yb,ye,x,sg,m)
        wall(-w/2,w/2,yb,ye,[],m,-d,-1,uo+3)
        # sides and back that somebody can see get windows too
        for sd,(ox,oz,a,L_) in enumerate(((-w/2,-d/2,-pi/2,d),(w/2,-d/2,pi/2,d),(0,-d,pi,w))):
            if L_<2.2:continue
            nx_,nz_=math.sin(a),math.cos(a);px,pz=ox+nx_*.7,oz+nz_*.7;q=Point(cx+c*px+s*pz,cz-s*px+c*pz)
            if any(f.contains(q) for f in FOOT if f.distance(Point(cx,cz))>.2 or 1) :continue
            with at(ox,0,oz,a):
                n_=max(1,int(L_/2.4));yy=ye-1.95
                while yy>gmin+1.6:
                    for i in range(n_):
                        if rr.random()<.72:appwin(-L_/2+L_*(i+.5)/n_+rr.uniform(-.15,.15),yy,.78,1.25,tr,st)
                    yy-=2.7
                rr.random()<.5 and ivy(-L_/2+.1,L_/2-.1,gmin,gmin+(ye-gmin)*rr.uniform(.4,.8),int(40*L_),.03,rr.randrange(999))
        if S.get('q',mt[0] in('rubb','bric','plas')):
            for q in(-1,1):
                for i in range(int((ye-gmin+.4)/.30)):l=.34 if i%2 else .20;b0(q*w/2-(l if q>0 else -.02),q*w/2+(.02 if q>0 else l),gmin-.4+i*.30,gmin-.4+i*.30+.27,-.02,.028,st)
        # roof
        rk=S.get('roof') or rr.choice('ggccs s'.replace(' ',''));pw=S.get('pt',rr.uniform(1.0,1.35));sg=rr.uniform(.03,.10)
        if rk in 'gc':
            hr=w/2*pw;yr=ye+hr;o=.16
            for z,F in((0,1),(-d,-1)):tri([(-w/2,ye,z),(w/2,ye,z),(0,yr,z)] if F>0 else [(w/2,ye,z),(-w/2,ye,z),(0,yr,z)],m)
            z0,z1=(o,-d-o) if rk=='g' else(-.02,-d+.02);k=(w/2+.18)/(w/2);ez=ye-hr*.18/(w/2)
            roofq((w/2+.18,ez+.05,z0),(w/2+.18,ez+.05,z1),(0,yr+.05,z0),(0,yr+.05,z1),SLT,sg);roofq((-w/2-.18,ez+.05,z1),(-w/2-.18,ez+.05,z0),(0,yr+.05,z1),(0,yr+.05,z0),SLT,sg)
            tube([(0,yr+.06,z0),(0,yr+.06-sg,-d/2),(0,yr+.06,z1)],.07,RDG,6,4)
            if rk=='c':[crow(q*(w/2+.10),ye-.10,q*.10,yr+.02,z,st,.30) for q in(-1,1) for z in(-.10,-d+.10)];box(.30,.42,.32,st,0,yr+.22,-.10,.02);finial(0,yr+.42,-.10,.9)
            else:
                for q in(-1,1):   # barge boards
                    a=np.array([q*(w/2+.20),ez-.02,z0]);b=np.array([0,yr+.02,z0]);u=b-a;L=np.linalg.norm(u);box(L,.20,.05,tr,*((a+b)/2),.004,'x',r=(0,0,math.atan2(u[1],u[0]) if q<0 else math.atan2(u[1],u[0])-pi))
                rr.random()<.6 and finial(0,yr+.05,z0,.8)
            if hr>1.7:
                yy=ye+.25;hh=min(1.05,hr*.42)
                if mt[0] in('ashl','rubb') and rr.random()<.5:cyl(.42,.42,.06,st,0,yy+hh*.55,.01,18,.01,r=(pi/2,0,0));cyl(.31,.31,.02,E_(0xffb868,0,1.6),0,yy+hh*.55,.036,18,0,r=(pi/2,0,0));[b0(*q,.04,.065,IRR) for q in((-.31,.31,yy+hh*.55-.014,yy+hh*.55+.014),(-.014,.014,yy+hh*.55-.31,yy+hh*.55+.31))]
                else:box(.72,hh+.20,.05,st,0,yy+hh/2,.015,.01);glassp(0,yy+hh/2,.50,hh,.045,litw());[b0(*q,.045,.075,tr) for q in((-.25,-.21,yy,yy+hh),(.21,.25,yy,yy+hh),(-.012,.012,yy,yy+hh),(-.25,.25,yy+hh/2-.012,yy+hh/2+.012),(-.25,.25,yy,yy+.04),(-.25,.25,yy+hh-.04,yy+hh))]
            for q in(-1,1):gutter_z(q*(w/2+.20),ez+.02,z0,z1)
            ch=S.get('ch',1);cz=-d*rr.uniform(.3,.75)
            if ch:chimney(rr.choice([-1,1])*w*.16,ye+hr*.5,yr+rr.uniform(.7,1.2),cz,rr.uniform(.7,1.1),.52,m if mt[0]!='plas' else M('bric',0x6a4436,.85),rr.randrange(2,5),rr.random()<.55)
        else:
            hr=d/2*pw;yr=ye+hr;o=.24;zc=-d/2;ez=ye-hr*o/(d/2)
            roofq((-w/2-.03,ez+.05,o),(w/2+.03,ez+.05,o),(-w/2-.03,yr+.05,zc),(w/2+.03,yr+.05,zc),SLT,sg);roofq((w/2+.03,ez+.05,-d-o),(-w/2-.03,ez+.05,-d-o),(w/2+.03,yr+.05,zc),(-w/2-.03,yr+.05,zc),SLT,sg);tube([(-w/2,yr+.06,zc),(0,yr+.06-sg,zc),(w/2,yr+.06,zc)],.07,RDG,6,4)
            for q in(-1,1):
                P=[(q*w/2,ye,0),(q*w/2,ye,-d),(q*w/2,yr,zc)];t=TS[m['tex']];tri(P if q>0 else P[::-1],m,[(p[2]/t,p[1]/t) for p in(P if q>0 else P[::-1])]);[tube([(q*w/2,ye-.02,z),(q*w/2,yr+.10,zc)],.09,st,4,1) for z in(.10,-d-.10)]
            gutter(-w/2,w/2,ez,o+.03,(w/2-.12)*rr.choice([-1,1]),gmin-.1)
            nd=0 if hr<1.5 else max(1,int(w/2.2))
            for i in range(nd):x=-w/2+w*(i+.5)/nd;dormer(x,ye+.42,-.42/pw-.05,.92,1.05,tr)
            for q in(-1,1):rr.random()<.7 and chimney(q*(w/2-.32),ye,yr+rr.uniform(.7,1.1),zc,.55,rr.uniform(.9,1.3),m if mt[0]!='plas' else M('bric',0x6a4436,.85),rr.randrange(2,5),rr.random()<.5)
        if S.get('tur'):x=S['tur']*(w/2-.10);turret(x,y1+.4,ye+.9,.05,.78,m,rr.uniform(2.1,2.9),2)
        if S.get('ivy'):q=rr.choice([-1,1]);ww=w*rr.uniform(.35,.6);a=(-w/2 if q<0 else w/2-ww);ivy(a+.05,a+ww-.05,gmin if kind!='x' else y1+.2,gmin+(ye-gmin)*rr.uniform(.55,.95),int(430*S['ivy']),.03,rr.randrange(999))
        if S.get('sign'):hangsign(S['sign'],S.get('sx',-w/2+.35),y1+.02)
        if S.get('lan'):lantern_w(S['lan']*(w/2-.55),gmax+2.35)
        if S.get('plate'):pic(S['plate'],.95,0,S.get('px',w/2-.75),gmax+2.75,.022,rough=.35)
    return ye
def appwin(x,y,w,h,tr,st):   # a window laid on a wall
    lit=litw();box(w+.30,h+.34,.05,st,x,y+h/2,.012,.008);glassp(x,y+h/2,w,h,.040,lit);[b0(*q,.038,.066,tr) for q in((x-w/2,x-w/2+.05,y,y+h),(x+w/2-.05,x+w/2,y,y+h),(x-.011,x+.011,y,y+h),(x-w/2,x+w/2,y+h*.5-.022,y+h*.5+.022),(x-w/2,x+w/2,y,y+.05),(x-w/2,x+w/2,y+h-.05,y+h))];box(w+.34,.08,.15,st,x,y-.10,.06,.008)
def gutter_z(x,y,z0,z1):tube([(x,y,z0),(x,y,z1)],.05,IRO,6,1)
# ================================================================ rooms one can go into
def shelfwall(x0,x1,z,y0,y1,dp=.27,step=.335,sd=1,loose=.35,tall=0):
    """book shelves along x with their backs at z, facing +z"""
    w=x1-x0;n=max(1,round(w/.92));cw=w/n;[b0(x0+i*cw-.016,x0+i*cw+.016,y0,y1,z,z+dp,DOK) for i in range(n+1)];b0(x0,x1,y0,y0+.08,z,z+dp-.01,DOK);box(w+.06,.09,dp+.06,DOK,(x0+x1)/2,y1+.045,z+dp/2,.012);b0(x0,x1,y0,y1,z,z+.012,DARK);k=int((y1-y0-.08)/step);sp=(y1-y0-.08)/k
    for j in range(k):
        y=y0+.08+j*sp;b0(x0,x1,y-.011,y+.011,z,z+dp,DOK)
        for i in range(n):
            a=x0+i*cw+.018;b=a+cw-.036
            if rr.random()<loose:   # real volumes, some leaning, some lying
                x=a;c0=rr.randrange(12)
                while x<b-.05:
                    t=rr.uniform(.018,.05);h=min(sp-.035,rr.uniform(.18,.30));c=BKC[rr.randrange(12)];dd=rr.uniform(.13,.20);box(t-.002,h,dd,M('flat',c,.6),x+t/2,y+.011+h/2,z+dp-.03-dd/2,0);rr.random()<.7 and [box(t-.001,.006,.001,BSS,x+t/2,y+.011+h*q,z+dp-.0295,0) for q in(.16,.80,.86)];x+=t
                    if rr.random()<.10:x+=rr.uniform(.04,.14)
                    if rr.random()<.05 and x<b-.24:[box(.19,.03,.15,M('flat',BKC[rr.randrange(12)],.6),x+.10,y+.027+q*.031,z+dp-.12,0) for q in range(rr.randrange(2,6))];x+=.22
            else:
                h=sp-.035-rr.random()*.03;u=PR[f'bs{rr.randrange(6)}'];f0=rr.uniform(0,.22);f1=f0+.76;V=np.array([(a,y+.011,z+dp-.045),(b,y+.011,z+dp-.045),(b,y+.011+h,z+dp-.045),(a,y+.011+h,z+dp-.045)]);U=np.array([(u[0]+(u[2]-u[0])*p,v) for p,v in((f0,u[1]),(f1,u[1]),(f1,u[3]),(f0,u[3]))]);F=np.array([(0,1,2),(0,2,3)]);add(V,F,M('prt',None,.6),U=U[F])
BKC=[0x4a1c18,0x22301f,0x1c2838,0x5a4020,0x38203a,0x2a2420,0x6a4a2a,0x3a2416,0x1a3434,0x6a2a1c,0x7a6844,0x403c38]
def stack(x,y,z,n,ry=0):
    for i in range(n):w,d=rr.uniform(.17,.24),rr.uniform(.13,.17);t=rr.uniform(.022,.05);box(w,t-.001,d,M('flat',BKC[rr.randrange(12)],.6),x+rr.uniform(-.012,.012),y+t/2,z+rr.uniform(-.012,.012),0,r=(0,ry+rr.uniform(-.25,.25),0));y+=t
    return y
def readlamp(x,y,z,c=0x1f4a34,e=15):   # a banker's lamp
    lathe([(0,0),(.075,0),(.08,.012),(.02,.03),(.011,.05),(.011,.26)],BSS,x,y,z,14);lathe([(.085,-.045),(.075,.0),(.03,.035),(0,.038)],M('flat',c,.12),x,y+.285,z,16,sc=(1.35,.8));cyl(.03,.03,.02,E_(0xffd890,0,10),x,y+.262,z,10,0);L_point((x,y+.20,z),.04,e*LK[0],(1,.74,.44))
def pend(x,y,z,yt,s=1.,e=95,c=0x3a2a1c):cyl(.006*s,.006*s,yt-y,IRO,x,(y+yt)/2,z,5,0);lathe([(.17*s,-.02),(.155*s,.04),(.08*s,.12*s),(.025,.15*s)],M('flat',c,.35,.3),x,y,z,18);lathe([(0,-.05),(.035,-.04),(.045,0),(.03,.05),(0,.06)],E_(0xffd08a,0,10),x,y,z,12);L_point((x,y-.07,z),.05,e*LK[0],(1,.75,.47))
LK=[1.]
def armchair(x,y,z,ry,c=0x5a2420):
    m=M('leat',c,.45)
    with at(x,y,z,ry):loft([(.62,.60,.08,.16),(.66,.64,.10,.30),(.62,.58,.10,.42)],m,0,0,.02,5);loft([(.70,.20,.09,.16),(.72,.22,.10,.60),(.66,.18,.08,.98),(.50,.12,.05,1.06)],m,0,0,-.30,5);[loft([(.15,.62,.06,.16),(.17,.64,.07,.52),(.20,.62,.09,.60),(.12,.54,.05,.64)],m,q*.38,0,.0,5) for q in(-1,1)];[cyl(.022,.03,.16,DOK,a*.32,.08,b*.24,8,0) for a in(-1,1) for b in(-1,1)]
def rugp(n,x,y,z,w,ry=0):pic(n,w,0,x,y+.006,z,ry,-pi/2,rough=.95)
def gclock(x,y,z,ry,s=1.,k=0,c=0x3c2212):   # long-case clock
    m=M('wood',c,.35)
    with at(x,y,z,ry,s):box(.46,.38,.28,m,0,.19,0,.012);box(.34,1.05,.22,m,0,.90,0,.008);box(.48,.50,.27,m,0,1.66,0,.012);box(.56,.07,.33,m,0,1.94,0,.014);prism([(-.27,0),(.27,0),(.18,.10),(.06,.17),(0,.26),(-.06,.17),(-.18,.10)],.06,m,0,1.97,.09);disc(f'ck{k}',.19,0,1.66,.137,.2,(0,.25));lathe([(.185,-.006),(.20,-.006),(.20,.006),(.185,.006)],BSS,0,1.66,.137,24,(pi/2,0,0));box(.20,.80,.006,DARK,0,.92,.112,0);cyl(.004,.004,.62,BSS,0,1.0,.118,5,0);cyl(.065,.065,.012,BSS,.02,.68,.12,18,.003,r=(pi/2,0,0))
def globe(x,y,z,s=1.):lathe([(0,0),(.12*s,0),(.12*s,.015),(.02*s,.05*s),(.014*s,.16*s)],DOK,x,y,z,14);blob(.13*s,M('flat',0x7a6a42,.35),x,y+.30*s,z,am=0,nu=16,nv=10);tube([(x+math.sin(t)*.15*s,y+.30*s+math.cos(t)*.15*s,z) for t in np.linspace(.3,3.3,13)],.006*s,BSS,5,1)
def shell(hw,L,y,H,wm,fm,cm,beams=4,back=1):
    """room x ±hw, z -.12 … -L"""
    fl(-hw,hw,-L,.0,y,fm,1);wallZ(-L,-.12,y,y+H,-hw,1,wm);wallZ(-L,-.12,y,y+H,hw,-1,wm);back and wallX(-hw,hw,y,y+H,-L,1,wm);flat(-hw,hw,-L,0,y+H,-1,cm);[bx(-hw,hw,y+H-.17,y+H,z-.08,z+.08,DOK,.01,'x') for z in np.linspace(-.6,-L+.4,beams)]
def frontin(hw,y,H,ops,m):wall(-hw-.3,hw+.3,y-.3,y+H,ops,m,-.14,-1)
def bigwin(a,b,y0,y1,m,nx,ny,z=-.07):
    quad([(a,y0,z),(b,y0,z),(b,y1,z),(a,y1,z)],GLS);[b0(a+(b-a)*i/nx-(.03 if i in(0,nx) else .013),a+(b-a)*i/nx+(.03 if i in(0,nx) else .013),y0,y1,z-.03,z+.03,m) for i in range(nx+1)];[b0(a,b,y0+(y1-y0)*i/ny-(.03 if i in(0,ny) else .013),y0+(y1-y0)*i/ny+(.03 if i in(0,ny) else .013),z-.03,z+.03,m) for i in range(ny+1)]
def opendoor(x,y,w,h,m,side=1,ang=1.45):   # leaf swung inwards, hung on one side
    with at(x-side*w/2,y,-.14,side*ang if side>0 else pi-ang*-1*0-ang):
        pass
    X=x-side*w/2
    with at(X,y,-.16,side*(ang)):
        L=w;q=side;b0(min(0,q*L),max(0,q*L),.01,.85,-.02,.02,m);b0(min(0,q*L),max(0,q*L),h-.12,h-.01,-.02,.02,m);[b0(min(p,p+q*.09),max(p,p+q*.09),.01,h-.01,-.02,.02,m) for p in(0,q*(L-.09))];quad([(min(0,q*L),.85,0),(max(0,q*L),.85,0),(max(0,q*L),h-.12,0),(min(0,q*L),h-.12,0)],GLS);[b0(min(0,q*L),max(0,q*L),v-.01,v+.01,-.012,.012,m) for v in(1.25,1.65)];b0(q*L/2-.01,q*L/2+.01,.85,h-.12,-.012,.012,m);cyl(.03,.03,.10,BSS,q*(L-.10),1.02,0,10,.006,r=(pi/2,0,0))
def front_common(S,x0,x1,dx,F,ge,n,m,m2,hw,ty,sy,nx,ny,H,wood):
    DOORS.append(world((dx,F,0)));DOORS.append(world(((x0+x1)/2,F,0)))
    
    a,b=-hw-.28,hw+.28;fb=min(ge(a),ge(b))-.5;dw=.98
    b0(x0-.02,x1+.02,fb,sy,-.14,.04,m);k=max(2,round((x1-x0)/.75));[box((x1-x0)/k-.14,min(.42,sy-max(ge(x0),ge(x1))-.12),.03,m2,x0+(x1-x0)*(i+.5)/k,(sy+max(ge(x0),ge(x1)))/2-.02,.045,.01) for i in range(k)];box(x1-x0+.10,.07,.26,m2,(x0+x1)/2,sy+.02,.05,.012);bigwin(x0,x1,sy+.05,ty,m,nx,ny)
    for q in sorted({a+.10,b-.10,x0-.09 if dx<x0 else x1+.09}):b0(q-.10,q+.10,fb,ty+.02,-.14,.12,m);box(.24,.12,.30,m2,q,ty-.02,.03,.012);box(.12,1.5,.02,m2,q,sy+.55,.125,.008);box(.25,.30,.29,m2,q,max(ge(q),F-.3)+.10,.0,.012)
    fh=(b-a-.2)/PR[n][4];fh=min(fh,.72);b0(a,b,ty,ty+fh+.10,-.14,.12,m);pic(n,fh*PR[n][4],0,(a+b)/2,ty+fh/2+.05,.124,rough=.4);box(b-a+.20,.08,.40,m2,(a+b)/2,ty+fh+.13,.14,.018);roofq((a-.10,ty+fh+.17,.36),(b+.10,ty+fh+.17,.36),(a-.10,ty+fh+.32,.0),(b+.10,ty+fh+.32,.0),LEDm,0,1,1);[box(.14,fh+.16,.30,m2,q,ty+fh/2+.05,.12,.02) for q in(a+.05,b-.05)]
    for q in np.linspace(a+.7,b-.7,3):tube([(q,ty+fh+.15,.32),(q,ty+fh+.34,.48),(q,ty+fh+.22,.64)],.011,BSS,5,3);lathe([(.07,0),(.06,.035),(.02,.07)],BSS,q,ty+fh+.14,.64,10);area((q,ty+fh+.13,.63),.12,.12,9,(1,.72,.42),(0,-.8,-.6),0,2.2)
    # doorway
    da,db=dx-dw/2,dx+dw/2;[b0(q-.05,q+.05,F-.05,ty,-.16,.02,m) for q in(da-.03,db+.03)];b0(da,db,F+2.18,F+2.26,-.16,.02,m);F+2.3<ty and glassp(dx,(F+2.26+ty)/2,dw,ty-F-2.26,-.08,.9,k=5);opendoor(dx,F,dw,2.17,m,1 if dx<0 else -1);n_=max(1,round((F-ge(dx))/.16));box(dw+.30,.30,.62,TRMd,dx,F-.152,.02,.015);n_>1 and [box(dw+.5,.30,.36+.3*i,TRMd,dx,F-.15-.16*i,.16+.15*i,.015) for i in range(1,n_)]
    return fh
def in_bk(m,ge,gmax,y1,ye):
    INS[0]=1;LK[0]=2.9;hw,L,F,H=BK['hw'],BK['hd']*2+.12,BK['y'],3.12;w1=M('wood',0x1d2e28,.4);w2=M('wood',0x2b4138,.4);ty=F+2.62;sy=F+.52;x0,x1=-1.02,2.42
    front_common(None,x0,x1,BK['dx'],F,ge,'s_bk',w1,w2,hw,ty,sy,7,4,H,0)
    hangsign('h_bk',-hw-.05,ty+1.25,.74,.62)
    ops=[(x0,x1,sy,ty),(BK['dx']-.49,BK['dx']+.49,F-.3,ty)];frontin(hw,F,H,ops,M('plas',0x8a6a48,.9));shell(hw,L,F,H,M('plas',0x7a5a3e,.9),M('wood',0x5a3c24,.45),M('plas',0xa88a60,.9),5)
    shelfwall(-hw+.02,hw-.02,-L+.02,F,F+2.86,.28);  # the back
    with at(-hw+.02,0,-.0,pi/2):shelfwall(1.55,L-.32,.0,F,F+2.86,.27)
    with at(hw-.02,0,0,-pi/2):shelfwall(-L+.32,-1.05,.0,F,F+2.86,.27)
    # the window step: open books, a globe, a lamp, stacks
    b0(x0,x1,F,sy+.03,-.62,-.14,DOK);box(x1-x0,.03,.52,OLD,(x0+x1)/2,sy+.045,-.39,.006);Y=sy+.06
    for i,x in enumerate(np.linspace(x0+.25,x1-.28,8)):
        if i in(2,5):
            with at(x,Y,-.36,.15*(-1)**i,1,-.55):box(.32,.02,.22,M('flat',0x4a1c18,.6),0,.10,-.01,.002);pic('page',.30,.205,0,.10,.0025,rough=.8)
        elif i==4:globe(x,Y,-.40,.95)
        elif i==7:readlamp(x,Y,-.40,0x6a2a1c,11)
        else:
            t=stack(x,Y,-.42,rr.randrange(2,6));
            with at(x,t,-.36,rr.uniform(-.2,.2),1,-.28):n=f'bc{i%8}';box(.165,.23,.03,M('flat',BKC[(i*5+2)%12],.6),0,.115,-.016,0);pic(n,.165,.23,0,.115,.0005,rough=.55)
    area(((x0+x1)/2,ty-.08,-.42),x1-x0-.3,.22,60,(1,.70,.38));area(((x0+x1)/2,sy+1.0,.10),x1-x0-.3,1.5,46,(1,.64,.32),(0,-.4,1))
    # middle table, the desk at the back with the keeper, ladder, chair
    TBX,TBZ=.15,-2.55;box(1.25,.045,.72,DOK,TBX,F+.76,TBZ,.01);[lathe([(.03,0),(.022,.2),(.035,.4),(.024,.6),(.04,.74)],DOK,TBX+a*.54,F,TBZ+b*.28,10) for a in(-1,1) for b in(-1,1)];[stack(TBX-.48+i*.24,F+.783,TBZ+(-.16 if i%2 else .14),rr.randrange(2,8),i) for i in range(5)]
    with at(TBX+.05,F+.785,TBZ+.20,.2):pic('page',.34,0,0,.012,0,0,-pi/2);box(.35,.01,.235,M('flat',0x2a2420,.6),0,.005,0,0)
    readlamp(TBX+.02,F+.783,TBZ-.12,0x1f4a34,20)
    DX,DZ=1.25,-4.35;box(1.5,.05,.62,DOK,DX,F+.80,DZ,.01);b0(DX-.72,DX-.30,F,F+.78,DZ-.26,DZ+.26,DOK);b0(DX+.30,DX+.72,F,F+.78,DZ-.26,DZ+.26,DOK);b0(DX-.30,DX+.30,F+.25,F+.78,DZ+.22,DZ+.25,DOK);readlamp(DX+.52,F+.825,DZ+.05,0x1f4a34,18);stack(DX-.52,F+.825,DZ+.02,5,.2);stack(DX-.24,F+.825,DZ-.10,3,.9)
    with at(DX+.12,F+.828,DZ+.08,.1):pic('page',.30,0,0,.008,0,pi,-pi/2)
    lathe([(0,0),(.035,0),(.04,.05),(.028,.06),(.028,.065),(0,.065)],M('flat',0x141828,.1),DX+.30,F+.825,DZ+.16,10);tube([(DX+.30,F+.87,DZ+.16),(DX+.34,F+1.0,DZ+.14),(DX+.42,F+1.10,DZ+.12)],[.003,.012,.002],M('clot',0xe8e0d0,.9),5,3)
    with at(-hw+.62,F,-3.3,pi/2,1,-.24):   # rolling ladder
        for q in(-1,1):tube([(q*.22,0,.0),(q*.19,2.85,.0)],.022,OLD,8,1)
        [tube([(-.21+.003*i,.28+i*.29,0),(.21-.003*i,.28+i*.29,0)],.015,OLD,6,1) for i in range(9)]
    armchair(-1.75,F,-4.55,.85);rugp('rg0',.1,F,-2.5,2.6,0)
    lathe([(0,0),(.16,0),(.16,.02),(.03,.05),(.02,.5),(.22,.52),(.23,.54),(0,.54)],DOK,-1.05,F,-4.85,16);stack(-1.05,F+.54,-4.85,3);[ (stack(x,F,z,n,x)) for x,z,n in((-2.05,-1.0,9),(2.1,-3.5,7),(-1.75,-2.3,0+5),(.2,-4.9,11),(2.15,-1.35,8))]
    pend(.2,F+2.25,-1.55,F+H,1.15,34);pend(.2,F+2.25,-3.7,F+H,1.15,34)
    [ (tube([(q,F+H-.17,-.9-i),(q,F+H-.36,-.9-i)],.004,IRO,4,1,False)) for q,i in()]
def in_an(m,ge,gmax,y1,ye):
    LK[0]=2.0;hw,L,F,H=AN['hw'],AN['hd']*2+.12,AN['y'],2.85;w1=M('wood',0x35161a,.4);w2=M('wood',0x4c2428,.4);ty=F+2.42;sy=F+.62;x0,x1=-2.02,.42;dx=AN['dx']
    front_common(None,x0,x1,dx,F,ge,'s_an',w1,w2,hw,ty,sy,5,4,H,0);hangsign('h_an',-hw+.0,ty+1.15,.70,.60);ops=[(x0,x1,sy,ty),(dx-.49,dx+.49,F-.3,ty)];frontin(hw,F,H,ops,M('plas',0x4a4038,.9));shell(hw,L,F,H,M('plas',0x4c5148,.9),M('wood',0x4a3020,.45),M('plas',0x8a7a5a,.9),4)
    # the wall of clocks, none agrees with another
    for i in range(17):
        x=-1.85+(i%6)*.62+(i//6%2)*.28;y=F+1.25+(i//6)*.56+rr.uniform(-.06,.06);r=rr.uniform(.13,.24)
        if x<hw-.25:
            with at(x,y,-L+.02):cyl(r+.035,r+.035,.05,[DOK,BSS,IRO,OLD][i%4],0,0,.025,22,.008,r=(pi/2,0,0));disc(f'ck{(i*3)%4}',r*.98,0,0,.053,.2,(0,.3))
    gclock(-hw+.26,F,-3.9,pi/2,1.05,1);gclock(-hw+.26,F,-3.15,pi/2,.96,2,0x5a3418);gclock(hw-.24,F,-4.1,-pi/2,1.02,3,0x2a1a10)
    box(1.7,.05,.52,OLD,-.2,F+.86,-3.95,.01);[b0(-.2+q*.78-.04,-.2+q*.78+.04,F,F+.86,-4.15,-3.75,OLD) for q in(-1,1)];b0(-1.0,.6,F,F+.80,-3.76,-3.73,OLD)
    # side table with a music box and curios
    with at(hw-.32,F,-2.4,-pi/2):
        box(1.5,.045,.52,DOK,0,.80,0,.01);[cyl(.022,.028,.80,DOK,a*.66,.40,b*.2,8,0) for a in(-1,1) for b in(-1,1)];box(.26,.12,.18,M('wood',0x6a3420,.3),-.45,.885,.02,.01);box(.26,.012,.18,M('wood',0x6a3420,.3),-.45,1.02,-.07,.004,r=(-1.2,0,0));cyl(.03,.03,.16,BSS,-.45,.95,.02,14,.003,r=(0,0,pi/2));globe(.02,.82,0,.85);cand(.34,.82,.08,3);cand(.46,.82,-.06,2);tube([(.62,.82,.0),(.60,1.02,.02),(.52,1.18,.06)],[.03,.02,.034],BSS,10,3)
        for y in(1.45,1.95):b0(-.8,.8,y-.02,y,-.28,-.02,DOK);[(jar(-.68+i*.19,y,-.14,i+int(y*3)) if i%3 else (lathe([(0,0),(.05,0),(.06,.06),(.03,.12),(.05,.18),(.04,.19)],[COP,BSS,M('flat',0x2a3a5a,.12)][i//3%3],-.68+i*.19,y,-.14,14))) for i in range(8)]
    for i,(x,y,n,w) in enumerate(((-hw+.02,1.95,'pt5',.52),(-hw+.02,1.8,'pt0',.62))):frame(n,w,x,F+y,-1.0-i*.75,pi/2,BSS,.05)
    # in the window: a brass telescope on legs, a birdcage with nobody in it, lamps
    b0(x0,x1,F,sy+.03,-.70,-.14,DOK);Y=sy+.04;tube([(x0+.35,Y+.42,-.55),(x0+.75,Y+.62,-.32)],[.035,.05],BSS,14,1);[tube([(x0+.55,Y+.50,-.44),(x0+.55+math.sin(a)*.18,Y,-.44+math.cos(a)*.18)],.010,OLD,6,1) for a in(0,2.1,4.2)]
    cx=x0+1.35
    with at(cx,Y,-.42):[tube([(math.sin(a)*.15,.02,math.cos(a)*.15),(math.sin(a)*.15,.30,math.cos(a)*.15),(math.sin(a)*.09,.42,math.cos(a)*.09),(0,.46,0)],.0035,BSS,4,3,False) for a in np.linspace(0,6.283,17)[:-1]];cyl(.17,.17,.03,BSS,0,.015,0,20,.004);tube([(-.12,.20,0),(.12,.20,0)],.005,OLD,5,1);lathe([(.155,.29),(.16,.30),(.155,.31)],BSS,0,0,0,20);tube([(math.sin(t)*.03,.50+math.cos(t)*.03,0) for t in np.linspace(0,6.28,11)],.004,BSS,4,1,False)
    readlamp(x1-.32,Y,-.40,0x8a4a1c,11);hatb(x0+1.80,Y,-.34,1);cand(x0+1.05,Y,-.28,3);cand(x0+.18,Y,-.25,1)
    area(((x0+x1)/2,ty-.06,-.44),x1-x0-.3,.2,46,(1,.70,.38));area(((x0+x1)/2,sy+.9,.10),x1-x0-.3,1.3,32,(1,.64,.32),(0,-.4,1))
    # a small chandelier
    for k in range(6):a=k*pi/3;x,z=math.sin(a)*.30,-2.1+math.cos(a)*.30;tube([(0,F+2.12,-2.1),(x*.6,F+2.04,-2.1+(z+2.1)*.6),(x,F+2.12,z)],.008,BSS,5,3);cand(x,F+2.12,z,2)
    cyl(.012,.012,H-2.1,BSS,0,F+(H+2.1)/2,-2.1,6,0);L_point((0,F+2.05,-2.1),.12,120,(1,.75,.47));rugp('rg1',-.1,F,-2.1,2.3,0);armchair(-1.35,F,-1.55,1.2,0x2c3a2c);pend(-.3,F+2.1,-3.9,F+H,.8,22,0x1f3a2a);pic('nt',.42,0,.1,F+.55,-3.725)
def chair_(x,y,z,ry,c=0x3a2416):   # bentwood
    m=M('wood',c,.4)
    with at(x,y,z,ry):cyl(.20,.20,.03,m,0,.45,0,18,.006);[tube([(a*.14,.44,b*.14),(a*.18,0,b*.18)],.014,m,6,1) for a in(-1,1) for b in(-1,1)];tube([(-.17,.45,-.13),(-.18,.75,-.19),(-.11,.92,-.22),(.11,.92,-.22),(.18,.75,-.19),(.17,.45,-.13)],.014,m,7,4);tube([(-.10,.45,-.16),(-.10,.70,-.19),(0,.80,-.205),(.10,.70,-.19),(.10,.45,-.16)],.010,m,6,3);lathe([(.13,.18),(.14,.18),(.14,.20),(.13,.20)],m,0,0,0,14)
def ctable(x,y,z,r=.34,candle=1,cup=1):
    cyl(r,r,.03,DOK,x,y+.735,z,24,.006);lathe([(0,0),(.20,0),(.20,.02),(.05,.05),(.028,.10),(.028,.72)],IRO,x,y,z,14);Y=y+.75
    if candle:lathe([(.034,0),(.042,.05),(.034,.10)],GLM,x,Y,z,12);cyl(.018,.018,.04,M('flat',0xe8dcc0,.4),x,Y+.02,z,8,0);lathe([(0,0),(.007,.010),(.004,.026),(0,.036)],E_(0xffd080,0,9),x,Y+.042,z,6);L_point((x,Y+.14,z),.03,5,(1,.66,.34))
    if cup:
        for q in(-1,1):lathe([(0,.004),(.07,.004),(.075,.012)],CER,x+q*r*.55,Y,z+.06*q,16);lathe([(.02,0),(.036,.03),(.040,.055),(.037,.055),(.030,.020),(0,.012)],CER,x+q*r*.55,Y+.010,z+.06*q,14)
def in_cf(m,ge,gmax,y1,ye):
    LK[0]=1.7;hw,L,F,H=CF['hw'],CF['hd']*2+.12,CF['y'],2.85;w1=M('wood',0x20323c,.4);w2=M('wood',0x33505c,.4);ty=F+2.42;sy=F+.60;x0,x1=-.80,2.32;dx=CF['dx']
    front_common(None,x0,x1,dx,F,ge,'s_cf',w1,w2,hw,ty,sy,6,3,H,0);hangsign('h_cf',-hw-.05,ty+1.15,.70,.60);ops=[(x0,x1,sy,ty),(dx-.49,dx+.49,F-.3,ty)];frontin(hw,F,H,ops,M('plas',0xa08a68,.9));shell(hw,L,F,H,M('plas',0xa88f6a,.9),M('hino',0x7a5636,.4),M('plas',0xb8a27c,.9),4)
    for z0,z1,x,s in((-L,-.12,-hw+.004,1),(-L,-.12,hw-.004,-1)):wallZ(z0,z1,F,F+1.0,x,s,DOK);b0(min(x,x+s*.04),max(x,x+s*.04),F+1.0,F+1.05,z0,z1,DOK)
    # counter with cakes, urn and kettles; dresser with cups; a hearth
    b0(-.4,2.2,F,F+.98,-3.75,-3.35,w1);box(2.75,.05,.56,OLD,.9,F+1.0,-3.55,.012);[box(.56,.62,.02,w2,-.02+i*.66,F+.50,-3.345,.01) for i in range(4)]
    for i,x in enumerate((-.1,.30,.72)):
        Y=F+1.026;lathe([(0,0),(.06,0),(.03,.02),(.02,.09),(.15,.11),(.155,.12),(0,.12)],CER,x,Y,-3.55,18);k=i%3;cyl(.12,.12,.075,M('flat',[0xc88a4a,0x5a2a16,0xf0e0c0][k],.5),x,Y+.158,-3.55,20,.01);cyl(.118,.118,.012,M('flat',[0xf4ead4,0x3a180c,0xb83040][k],.35),x,Y+.20,-3.55,20,.004);lathe([(.145,0),(.145,.14),(.10,.20),(0,.22)],GLS,x,Y+.12,-3.55,18);blob(.018,GLS,x,Y+.35,-3.55,am=0)
    lathe([(0,0),(.13,0),(.14,.04),(.11,.07),(.15,.16),(.15,.36),(.09,.44),(.04,.47),(.03,.53),(0,.54)],COP,1.55,F+1.026,-3.6,18);tube([(1.55,F+1.15,-3.46),(1.55,F+1.14,-3.38)],.014,BSS,6,1)
    def ket(x,y,z,s=1.):lathe([(0,0),(.10*s,0),(.12*s,.05*s),(.10*s,.12*s),(.05*s,.15*s),(.02*s,.16*s),(.02*s,.18*s),(0,.185*s)],COP,x,y,z,16);tube([(x+.10*s,y+.05*s,z),(x+.17*s,y+.12*s,z),(x+.20*s,y+.15*s,z)],[.022*s,.012*s],COP,7,3);tube([(x-.08*s,y+.13*s,z),(x-.04*s,y+.24*s,z),(x+.04*s,y+.24*s,z),(x+.08*s,y+.13*s,z)],.008*s,DOK,6,3)
    ket(1.95,F+1.026,-3.55,1.1)
    for i,y in enumerate((1.35,1.75,2.15)):b0(-.3,2.4,F+y-.025,F+y,-L+.02,-L+.24,DOK);[(lathe([(.02,0),(.036,.03),(.042,.06),(.038,.06),(0,.01)],CER if j%3 else M('flat',0x3a5a6a,.15),-.18+j*.135,F+y,-L+.13,12) if i<2 else (ket(-.10+j*.30,F+y,-L+.14,.8) if j<8 else None)) for j in range(19 if i<2 else 8)]
    with at(-hw+.05,F,-2.75,pi/2):   # hearth
        b0(-.75,-.45,0,1.10,-.05,.30,TRM);b0(.45,.75,0,1.10,-.05,.30,TRM);b0(-.75,.75,.85,1.12,-.05,.30,TRM);box(1.70,.07,.44,OLD,0,1.15,.13,.012);b0(-.45,.45,0,.85,-.05,.01,DARK);box(.9,.04,.55,TRMd,0,.02,.28,.01);b0(-.70,.70,1.18,H,-.05,.16,M('plas',0x9a8260,.9));[tube([(-.26+i*.05,.10+i%2*.05,.06+i*.03),(.26-i*.03,.12+i%3*.05,.16-i*.02)],.04,M('wood',0x2a1a10,.9),7,1) for i in range(4)]
        for i in range(7):x=-.22+i*.07;h=rr.uniform(.12,.30);lathe([(0,0),(.035,.03),(.026,h*.5),(0,h)],E_([0xff8a2a,0xffb040,0xff6a1a][i%3],0,7),x,.16,.12,7)
        L_point((0,.34,.22),.10,60,(1,.46,.16));frame('pt1',.62,0,1.72,.165,0,BSS,.05);[cand(q*.6,1.185,.14,i) for i,q in enumerate((-1,1))];disc('ck3',.10,.36,1.30,.18)
    for x,z in((-.05,-1.15),(1.55,-1.05),(1.3,-2.35)):ctable(x,F,z);[chair_(x+math.sin(a)*.58,F,z+math.cos(a)*.58,a+pi) for a in((pi/2,-pi/2) if z<-2 else (1.2,-1.2))]
    [pend(x,F+2.12,z,F+H,.95,32,0x20323c) for x,z in((.7,-1.1),(1.2,-2.5))];pend(.9,F+2.05,-3.55,F+H,.8,24,0x20323c);pic('mn',.62,0,-1.75,F+1.55,-L+.02);frame('map',.62,hw-.01,F+1.65,-1.5,-pi/2,DOK,.03);rugp('rg1',-1.25,F,-2.7,1.6,pi/2)
    area(((x0+x1)/2,sy+.9,.10),x1-x0-.3,1.3,34,(1,.64,.32),(0,-.4,1))
# ================================================================ the row of houses: walk round the edge of the streets
_SP=[]   # stretches already taken: (x,z,r)
def place(R,w,d,S):
    cx,cz,ry=R['front'];s,c=W2(ry);bld(cx,cz,ry,w,d,S);P=Polygon([(cx+c*u+s*v,cz-s*u+c*v) for u,v in((-w/2,0),(w/2,0),(w/2,-d),(-w/2,-d))]);FOOT.append(P);return P
ENDS=[]   # (point, point, height, material) fronts of the special ones
with grp(0):
    place(BK,6.3,6.0,dict(mat=('rubb',0x5a5850),fl=3,k='x',ops=[(-BK['hw']-.28,BK['hw']+.28,0,BK['y']+2.62)],h0=3.75,roof='c',pt=1.25,fn=in_bk,tur=1,ivy=1.1,ori=0,tr=0x1d2e28,band=1,lan=0,nw=3))
    place(AN,5.2,5.2,dict(mat=('ashl',0x5a5652),fl=2,k='x',ops=[(-AN['hw']-.28,AN['hw']+.28,0,AN['y']+2.42)],h0=3.55,roof='s',fn=in_an,ori=1,wc=0x35161a,tr=0x2a2c2e,ivy=.6))
    place(CF,5.6,5.0,dict(mat=('plas',0x8a8470),fl=2,k='x',ops=[(-CF['hw']-.28,CF['hw']+.28,0,CF['y']+2.42)],h0=3.45,roof='g',pt=1.1,fn=in_cf,ori=0,tr=0xc4beb0,ivy=.9,nw=3))
    INS[0]=0
    SHN=[('s_0','ap','h_ap'),('s_2','pb','h_pb'),('s_1','pp',None),('s_3','cd',None),('s_4','hb',None),('s_5','ct',None),('s_6','ch',None),('s_7','fd',None)];si=0;last=None;prev=None;SEG=[]
    PAR=[]  # parapets
    TERR=shp(TER[0]).buffer(.25);FR3=[LineString(list(f.exterior.coords)[:2]) for f in FOOT[:3]];FM=[('rubb',0x5a5850),('ashl',0x5a5652),('plas',0x8a8470)]
    def owner(p):
        q=max(OUTS,key=lambda q:dep(q,*p)[0]);return q
    rings=[U_.exterior]+list(U_.interiors);FULL=unary_union([shp(q) for q in NET])
    PLT=dict()
    for ri,ring in enumerate(rings):
        C=LineString(ring.coords);L=C.length;s=0;first=None;pend_=None;hole=ri>0
        def outp(p,k=.01):   # outward normal
            pass
        while s<L-.4:
            p=np.array(C.interpolate(s).coords[0]);mid0=C.interpolate(min(L,s+1.6)).coords[0]
            def skip(P):
                x,z=P
                for i_,q_ in enumerate(FR3):
                    if q_.distance(Point(P))<(.95 if i_<2 else .8):return 'f%d'%i_
                if z>33.2:return 'gate'
                if x>30.6:return 'arch'
                if (TERR.contains(Point(P)) and x<-3.4) or (z>-27.6 and z<-24 and -4.5<x<.8):
                    if z>-26.2 or x<-13.4:return 'par'
                    if z<-29:return 'coll'
                return None
            k=skip(tuple(p))
            if k:
                if k=='par':PAR.append(tuple(p))
                if k[0]=='f' and not(SEG and SEG[-1]!='end' and SEG[-1][2]==k):
                    f_=list(FR3[int(k[1])].coords);f_=f_ if math.dist(f_[0],p)<math.dist(f_[1],p) else f_[::-1];SEG.append((f_[0],f_[1],k))
                s+=.25;prev=None;continue
            near=min(((ab,i) for i,ab in enumerate([0])),default=None)
            q=C.interpolate(s+1.5).coords[0];ow=owner(q);wid=ow[4]*2 if ow[0]=='c' else 2.
            alley=wid<2.7;w=rr.uniform(3.0,4.4) if alley else rr.uniform(3.7,5.6)
            # do not run into a taken stretch
            e=s+.5
            while e<min(L,s+w) and not skip(C.interpolate(e).coords[0]):e+=.25
            e=min(e,L);
            if e-s<.9:
                a=C.interpolate(s).coords[0];b=C.interpolate(e).coords[0];SEG.append((a,b,None));s=e;continue
            if L-e<1.6 and L-e>0 and not skip(C.interpolate(L-.1).coords[0]):e=L
            a=np.array(C.interpolate(s).coords[0]);b=np.array(C.interpolate(e).coords[0]);t=b-a;W=np.linalg.norm(t);
            if W<.6:s=e;continue
            t/=W;n=np.array([-t[1],t[0]]);m_=(a+b)/2
            q_=np.array(C.interpolate((s+e)/2).coords[0])
            if not U_.contains(Point(q_+n*.12)):n=-n
            # n looks into the street; push the front back until nothing sticks into it
            back=0
            for u in np.linspace(0,1,13):
                pp=np.array(C.interpolate(s+(e-s)*u).coords[0]);back=max(back,-np.dot(pp-a,n))
            a2,b2=a-n*(back+.03),b-n*(back+.03);c=(a2+b2)/2;ry=math.atan2(n[0],n[1])
            dd=6.0;st=.6
            for dp in np.arange(1.0,6.2,.25):
                Q=Polygon([tuple(v) for v in(a2-n*.02,b2-n*.02,b2-n*dp,a2-n*dp)])
                if FULL.buffer(.05).intersects(Q.buffer(-.04)) or any(f.intersection(Q).area>.35*Q.area+.3 for f in FOOT[3:]) or any(f.buffer(.06).intersects(Q) for f in FOOT[:3]):break
                dd=dp
            else:dd=6.0
            if dp==1.0:dd=.5
            SEG.append((tuple(a2),tuple(b2),dict(c=tuple(c),ry=ry,w=W+.0,d=dd,al=alley,hole=hole,ow=ow)));FOOT.append(Polygon([tuple(v) for v in(a2,b2,b2-n*dd,a2-n*dd)]));s=e
        SEG.append('end')
    # styles for each stretch
    ys={};nl=0;cnt=0;P_=None;T0=None;used=0
    def join(p,q,h0,h1,mt):   # the slit between two fronts
        a,b=np.array(p),np.array(q);W=np.linalg.norm(b-a)
        if W<.02 or W>3.2:return
        t=(b-a)/W;n=np.array([-t[1],t[0]]);c=(a+b)/2;n=n if U_.distance(Point(c+n*.4))<U_.distance(Point(c-n*.4)) else -n
        with at(c[0],0,c[1],math.atan2(n[0],n[1])):wall(-W/2-.06,W/2+.06,h0,h1,[],mt)
    prevE=None;firstE=None
    for g in SEG:
        if g=='end':
            if prevE and firstE and prevE[3]==0:join(prevE[0],firstE[4],min(prevE[1],firstE[1]),min(prevE[2],firstE[2]),prevE[5])
            prevE=firstE=None;continue
        a,b,D_=g;x,z=(a[0]+b[0])/2,(a[1]+b[1])/2;y0=g_(x,z)
        if isinstance(D_,str):
            mt=FM[int(D_[1])];e=(b,y0-1.5,y0+6.5,0,a,M(mt[0],mt[1],.82))
            if prevE:join(prevE[0],a,min(prevE[1],e[1]),min(prevE[2],e[2]),e[5])
            if firstE is None:firstE=e
            prevE=e;continue
        mt=STN[rr.randrange(12)]
        while mt==last:mt=STN[rr.randrange(12)]
        last=mt;mm=M(mt[0],mt[1],.82)
        low=D_ is not None and D_['hole'] and D_['c'][0]<3 and -26<D_['c'][1]<-8 and y0>9.0
        if D_ is None or D_['d']<1.7 or low:
            rr.random()   # too thin for a house: a high wall with ivy
            H=rr.uniform(3.0,3.8) if not low else 1.15;W=math.hypot(b[0]-a[0],b[1]-a[1]);mm=M('rubb',0x5d5c56,.85)
            t=np.array([b[0]-a[0],b[1]-a[1]])/max(W,1e-6);n=np.array([-t[1],t[0]]);c=np.array([x,z]);n=n if U_.contains(Point(c+n*.6)) or U_.distance(Point(c+n*.5))<U_.distance(Point(c-n*.5)) else -n;ry=math.atan2(n[0],n[1]) if D_ is None else D_['ry']
            with at(x,0,z,ry):
                ym=max(g_(*a),g_(*b));yl=min(g_(*a),g_(*b));wall(-W/2-.03,W/2+.03,yl-.9,ym+H,[],mm);wall(-W/2-.03,W/2+.03,yl-3,ym+H,[],mm,-.42,-1);box(W+.16,.12,.60,TRMd,0,ym+H+.06,-.21,.02);W>1.5 and rr.random()<(.4 if low else .8) and ivy(-W/2+.1,W/2-.1,yl,ym+H*rr.uniform(.6,1.),int(130*W),.03,rr.randrange(999));W>2 and not low and lantern_w(rr.uniform(-.3,.3)*W,ym+2.2)
            e=(b,yl-.9,ym+H,0,a,mm)
        else:
            al=D_['al'];X,Z=D_['c'];inn=-24.5<Z<-9.8 and -12.5<X<10.5;S=dict(mat=mt);w=D_['w'];S['fl']=(rr.choice([2,3,3]) if al else rr.choice([3,3,3,4,2]))
            if inn:S['fl']=2 if y0<9 else 1 if y0>10.5 and X<4 else 2;S['h0']=2.9;S['pt']=rr.uniform(.8,1.0);S['fl']=min(S['fl'],2)
            if X<-9 and Z<-12 and not inn:S['fl']=2
            if -13<X<2.5 and -25.5<Z<-8:S.update(fl=1 if y0>7.5 else 2,h0=2.75,pt=.8,fh=[2.4]*4,ch=1)
            if X<-12.5 and -26<Z<-20:S.update(fl=1,h0=2.6,pt=.75)
            cnt+=1
            if al:S['k']='b' if rr.random()<.62 else 'h';S['ori']=0 if S['k']=='b' else rr.random()<.3
            elif w>3.9 and si<len(SHN) and cnt%2==0:S['k']='s';S['shop']=SHN[si][:2];S['sign']=SHN[si][2];S['h0']=3.7;si+=1
            else:S['k']='h'
            S['ivy']=rr.choice([0,0,0,.8,1.1]) if S['k']!='b' else rr.choice([0,.9,1.3]);S['tur']=rr.choice([-1,1]) if (not al and rr.random()<.22 and S['fl']>2 and w>4) else 0;S['lan']=rr.choice([-1,1]) if (S['k']=='b' and rr.random()<.75) or (S['k']=='s' and rr.random()<.5) else 0
            if S['tur']:S['roof']=rr.choice('gs')
            ye=bld(X,Z,D_['ry'],w,D_['d'],S);PLT[(round(X,1),round(Z,1))]=(D_,S,ye);e=(b,y0-1,ye,0,a,mm)
        if prevE:join(prevE[0],a,min(prevE[1],e[1]),min(prevE[2],e[2]),mm)
        if firstE is None:firstE=e
        prevE=e
print('houses',len(PLT),'shops',si,'lanterns',len(LAN))
exec(open(D+'edt2.py').read())
