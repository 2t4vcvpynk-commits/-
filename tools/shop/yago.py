# dragonfly nymphs: parts(kind,hi,pose) -> [(tag, points, triangles, colour, leg index or -1)], head towards +z, belly on y=0, body length 1
import numpy as np,math,random
pi=math.pi
SP=dict(  # cols: base, light band, dark; w = half widths of head/thorax, abdomen profile
 gin=dict(n='ギンヤンマ',mm=48,hw=.088,ey=.052,th=.066,ab=[.058,.066,.074,.081,.087,.090,.088,.080,.066,.048],ht=.80,leg=.36,sp=(0,0,0,0,0,0,1,1,1,0),dor=0,hair=.25,py=.062,c=(0x74703a,0xa8a566,0x3d3a1e),wp=.24),
 oni=dict(n='オニヤンマ',mm=44,hw=.098,ey=.030,th=.083,ab=[.080,.090,.098,.104,.107,.106,.100,.088,.070,.048],ht=.86,leg=.40,sp=(0,0,0,0,0,0,0,1,1,0),dor=0,hair=1,py=.050,c=(0x5e4a2c,0x8a7146,0x33271a),wp=.26),
 aka=dict(n='シオカラトンボ',mm=22,hw=.128,ey=.040,th=.112,ab=[.112,.132,.148,.160,.166,.164,.152,.128,.092,.056],ht=.62,leg=.62,sp=(0,0,0,0,0,0,0,1,1,0),dor=1,hair=.7,py=.055,c=(0x7c6538,0xb39a62,0x3f3019),wp=.30),
 ito=dict(n='アオモンイトトンボ',mm=24,hw=.066,ey=.024,th=.044,ab=[.034,.034,.034,.034,.033,.032,.031,.029,.027,.024],ht=.95,leg=.38,sp=(0,)*10,dor=0,hair=.1,py=0,c=(0x7f8a48,0xb4bd7c,0x4a5228),wp=.17))
def hx(c):return np.array([(c>>16)/255,(c>>8&255)/255,(c&255)/255])
def tube(P,ra,n):
    P=np.asarray(P,float);V=[];up=None
    for i,p in enumerate(P):
        t=P[min(i+1,len(P)-1)]-P[max(i-1,0)];t/=np.linalg.norm(t)+1e-12
        if up is None:up=np.cross(t,(0,1,0) if abs(t[1])<.9 else (1,0,0))
        up=up-t*(up@t);up/=np.linalg.norm(up);s=np.cross(t,up);r=ra[i]
        for k in range(n):a=k/n*2*pi;V.append(p+(up*math.cos(a)+s*math.sin(a))*r)
    F=[]
    for i in range(len(P)-1):
        for k in range(n):a=i*n+k;b=i*n+(k+1)%n;F+=[(a,b,b+n),(a,b+n,a+n)]
    o=(len(P)-1)*n;F+=[(0,k+1,k) for k in range(1,n-1)]+[(o,o+k,o+k+1) for k in range(1,n-1)];return np.array(V),np.array(F)
def ell(c,r,nu,nv,ry=0):
    V=[];F=[]
    for j in range(nv+1):
        b=(j/nv-.5)*pi
        for i in range(nu):a=i/nu*2*pi;V.append((math.cos(a)*math.cos(b)*r[0],math.sin(b)*r[1],math.sin(a)*math.cos(b)*r[2]))
    for j in range(nv):
        for i in range(nu):a=j*nu+i;b=j*nu+(i+1)%nu;F+=[(a,b+nu,b),(a,a+nu,b+nu)]
    V=np.array(V);cy,sy=math.cos(ry),math.sin(ry);V=V@np.array([[cy,0,-sy],[0,1,0],[sy,0,cy]]);return V+np.array(c),np.array(F)
def loftz(R,n,pw=2.3,bow=None):   # rings (z, half width, top, bottom)
    V=[];F=[]
    for z,w,t,b in R:
        for k in range(n):
            a=k/n*2*pi;c,s=math.cos(a),math.sin(a);x=math.copysign(abs(c)**(2/pw),c)*w;y=math.copysign(abs(s)**(2/pw),s);y=(t+b)/2+y*(t-b)/2;V.append((x+(bow(z) if bow else 0),y,z))
    for i in range(len(R)-1):
        for k in range(n):a=i*n+k;b=i*n+(k+1)%n;F+=[(a,b,b+n),(a,b+n,a+n)]
    o=(len(R)-1)*n;F+=[(0,k+1,k) for k in range(1,n-1)]+[(o,o+k,o+k+1) for k in range(1,n-1)];V=np.array(V);F=np.array(F)
    if R[-1][0]<R[0][0]:F=F[:,::-1]
    return V,F
def parts(kind,hi=0,seed=0,ph=0.,breath=0.,turn=0.):
    q=SP[kind];rr=random.Random(seed);O=[];n=28 if hi else 9;base,lit,dk=[hx(c) for c in q['c']];ht=q['ht'];y0=.035   # clear of the ground
    bow=lambda z:turn*(z-.0)**2*(-1 if z<0 else .35)
    A=lambda tag,VF,c,l=-1:O.append((tag,VF[0],VF[1],np.asarray(c),l))
    Lh=.13 if kind!='aka' else .15;LT=.20 if kind!='ito' else .22;tail=.12 if kind!='ito' else .26;zt=.5-Lh-LT;La=1-Lh-LT-(tail if kind=='ito' else q['py']);hw=q['hw'];tw=q['th']
    # abdomen, ring by ring
    z=zt;aw=q['ab'];sg=[.7,.85,1,1.1,1.15,1.15,1.1,1,.9,.55];k=La/sum(sg);prev=tw*.92
    for i in range(10):
        L=sg[i]*k;w=aw[i]*(1+breath*.05*(1 if 3<=i<=8 else .4));wp=(aw[i-1] if i else prev)*(1+breath*.05);h=w*2*ht*(.86 if kind=='aka' else 1);hp=wp*2*ht*(.86 if kind=='aka' else 1)
        rows=[(0,wp*.93,hp*.94),(.12,wp*.98,hp*.99),(.55,(w+wp)/2*1.02,(h+hp)/2*1.01),(.90,w*1.02,h*1.03),(1.0,w*.97,h*.97)] if hi else [(0,wp*.95,hp*.96),(.85,w*1.02,h*1.02),(1.0,w*.95,h*.96)]
        c=base*(1+.08*(i%2)) if hi else [base,lit*.9,base*.8][i%3];A('ab',loftz([(z-t*L,a,y0+b*.97,y0+.02*(1-b)) for t,a,b in rows],n,2.2,bow),c)
        if q['sp'][i]:
            for s in(-1,1):b=np.array([s*w*.93+bow(z-L),y0+h*.42,z-L*.72]);A('sp',tube([b,b+np.array([s*w*.10,0,-L*.45]),b+np.array([s*w*.10,.0,-L*.80])],[w*.13,w*.07,.0008],5 if hi else 3),lit*.8)
        if q['dor'] and 2<i<9:b=np.array([bow(z),y0+h*.93,z-L*.5]);A('sp',tube([b,b+np.array([0,.022,-L*.35]),b+np.array([0,.018,-L*.62])],[.014,.009,.0008],5 if hi else 3),dk*1.2)
        z-=L;hl=h;wl=w
    ze=z
    if kind=='ito':   # three leaf-like gills
        for s in(-1,0,1):
            V=[];F=[];m=14 if hi else 5
            for i in range(m+1):
                t=i/m;w=.036*math.sin(pi*min(1,.10+t*.93))**.6;c=np.array([s*.075*t+bow(ze)+.02*math.sin(ph*2*pi+t*3)*t,y0+hl*.5+.02*(s==0)*t-.012*abs(s)*t,ze+.01-t*tail]);d=np.array([.35*s,1,0]) if s else np.array([.15,1,0]);d/=np.linalg.norm(d);V+=[c-d*w,c+np.array([.0025,0,0]),c+d*w]
            for i in range(m):a=i*3;F+=[(a,a+1,a+4),(a,a+4,a+3),(a+1,a+2,a+5),(a+1,a+5,a+4)]
            F=np.array(F);A('gill',(np.array(V),np.r_[F,F[:,::-1]]),lit*.95)
            if hi:A('vein',tube([V[i*3+1] for i in range(m+1)],[.0028*(1-i/m)+.0006 for i in range(m+1)],5),dk)
    else:   # the pyramid at the end
        for s,yy,l in((0,.62,1),(-1,.35,.92),(1,.35,.92),(-.6,.55,.55),(.6,.55,.55)):
            b=np.array([s*wl*.55+bow(ze),y0+hl*yy,ze+.006]);A('sp',tube([b,b+np.array([0,-.002,-q['py']*l*.6]),b+np.array([-s*wl*.18,-.004,-q['py']*l])],[wl*.30,wl*.18,.0008],6 if hi else 3),dk*1.3)
    # thorax in two parts, collar
    th=tw*2*(.92 if kind!='aka' else .80);A('th',loftz([(zt-.01,tw*.90,y0+th*.92,y0+.01),(zt+.05,tw*1.03,y0+th*1.04,y0),(zt+LT*.55,tw*1.0,y0+th*1.0,y0),(zt+LT*.72,tw*.84,y0+th*.88,y0+.012)],n,2.4),base*.95)
    A('th',loftz([(zt+LT*.68,tw*.80,y0+th*.84,y0+.018),(zt+LT*.80,tw*.90,y0+th*.90,y0+.016),(zt+LT*.93,tw*.80,y0+th*.82,y0+.022),(zt+LT*1.0,tw*.60,y0+th*.70,y0+.03)],n,2.4),lit*.85)
    # head: flat, wide, eyes at its corners, mask folded beneath
    zh=.5-Lh;hh=hw*1.15;hy=y0+.012;fr=.74 if kind!='gin' else .66
    A('hd',loftz([(zh-.004,hw*.62,hy+hh*.80,hy+.012),(zh+Lh*.18,hw*.90,hy+hh*.98,hy+.004),(zh+Lh*.45,hw*.98,hy+hh*1.0,hy),(zh+Lh*.72,hw*.86,hy+hh*.88,hy+.004),(zh+Lh*.92,hw*fr*.80,hy+hh*.62,hy+.014),(zh+Lh,hw*.42,hy+hh*.42,hy+.022)],n,2.5),base*1.02)
    e=q['ey'];ez=zh+Lh*(.42 if kind=='gin' else .55)
    for s in(-1,1):
        A('eye',ell((s*(hw*.98-e*.42),hy+hh*.62,ez),(e*.86,hh*.40,e*(1.35 if kind=='gin' else 1.05)),20 if hi else 7,12 if hi else 5,s*.35),np.array([.075,.075,.045]) if kind!='gin' else np.array([.16,.17,.075]))
        b=np.array([s*hw*.40,hy+hh*.62,zh+Lh*.90]);w=.012*math.sin(ph*2*pi*1+s);al=.115 if kind!='aka' else .10;A('ant',tube([b,b+np.array([s*.018,.018,al*.35]),b+np.array([s*.040+w,.024,al*.7]),b+np.array([s*.060+w*2,.014,al])],[.0058,.0046,.0030,.0009],5 if hi else 3),dk*1.3)
    A('mask',loftz([(zh+Lh*.05,hw*.34,hy+.008,hy-.024),(zh+Lh*.6,hw*.52,hy+.012,hy-.022),(zh+Lh*.98,hw*.50,hy+.030,hy-.008),(zh+Lh*1.08,hw*.30,hy+.026,hy+.006)],n//2*2,3),lit*.75)
    # wing pads over the first rings
    for s in(-1,1):
        for j,(o,lw) in enumerate(((.62,q['wp']),(.86,q['wp']*.92))):
            m=10 if hi else 3;V=[];F=[];W=tw*.40 if kind!='ito' else .020
            for i in range(m+1):
                t=i/m;w=W*(.62+.55*math.sin(pi*min(1,t*.95+.02)))*(1-t**5*.75);cx=s*tw*(.34+.18*t+(.16 if j else 0));cz=zt+LT*(.50-.10*j)-t*lw;cy=y0+th*(1.05-.04*j)+.010*math.sin(t*pi)-.030*t*(1 if kind!='aka' else .6)
                for u in(-1,-.3,.4,1):V.append((cx+u*w+bow(cz),cy-abs(u)**2*w*.35+(.004 if abs(u)<.5 else 0)-(s*u>0)*w*.12,cz))
            for i in range(m):
                for k_ in range(3):a=i*4+k_;F+=[(a,a+1,a+5),(a,a+5,a+4)]
            F=np.array(F);A('wing',(np.array(V),np.r_[F[:,::-1],F]),dk*1.55 if not j else dk*1.9)
            if hi:
                for u in(1,2):A('vein',tube([np.array(V[i*4+u])+(0,.0015,0) for i in range(m+1)],[.0022*(1-i/m)+.0005 for i in range(m+1)],4),dk*.8)
    # legs: thigh, shin, foot with two claws; banded
    LG=q['leg'];leg=0
    for i,(zz,an,l) in enumerate(((zt+LT*.86,.95,.80),(zt+LT*.52,.10,.92),(zt+LT*.18,-.72,1.18))):
        for s in(-1,1):
            j=rr.uniform(-.10,.10)+.10*math.sin(ph*2*pi+leg*1.9)*(.6 if leg%2 else .25);a=an+j;d=np.array([s*math.cos(a),0,math.sin(a)]);L=LG*l*.5;p0=np.array([s*tw*.80,y0+.020,zz]);p1=p0+d*L*.92+np.array([0,.085*l*(LG/.4),0]);a2=a-(.38 if i else -.30)*1;d2=np.array([s*math.cos(a2),0,math.sin(a2)]);p2=p1+d2*L*.98;p2[1]=.006;p3=p2+d2*L*.34;p3[1]=.003;r=.0125 if kind!='ito' else .0075;nn=9 if hi else 3
            if hi:
                for t0,t1,c in((0,.30,lit),(.30,.52,dk*1.4),(.52,.82,lit),(.82,1,dk*1.4)):
                    f=lambda t:p0+(p1-p0)*t+np.array([0,.010*math.sin(t*pi),0]);A('leg',tube([f(t0),f((t0+t1)/2),f(t1)],[r*(1.15-.35*t) for t in(t0,(t0+t1)/2,t1)],nn),c*.9,leg)
                for t0,t1,c in((0,.25,lit),(.25,.45,dk*1.4),(.45,1,lit*.95)):
                    f=lambda t:p1+(p2-p1)*t+np.array([0,.012*math.sin(t*pi),0]);A('leg',tube([f(t0),f((t0+t1)/2),f(t1)],[r*(.76-.28*t) for t in(t0,(t0+t1)/2,t1)],nn),c*.9,leg)
                A('leg',ell(p1,(r*.86,r*.86,r*.86),9,6),dk*1.3,leg)
                for t in np.linspace(.08,.95,16):
                    for w in(-1,1):b=p1+(p2-p1)*t;A('hair',tube([b,b+np.array([w*.4*d2[2]*.02,-.004,-w*.4*d2[0]*.02])*1.3+d2*.010],[.0011,.0003],3),dk,leg)
            else:A('leg',tube([p0,p1],[r*1.2,r*.95],3),dk*1.7,leg);A('leg',tube([p1,p2],[r*.85,r*.55],3),lit*.8,leg)
            A('leg',tube([p2,(p2+p3)/2,p3],[r*.50,r*.42,r*.30],nn) if hi else tube([p2,p3],[r*.5,r*.3],3),dk*1.5,leg)
            if hi:
                for w in(-1,1):A('leg',tube([p3,p3+d2*.012+np.array([w*d2[2]*.006,0,-w*d2[0]*.006]),p3+d2*.020+np.array([w*d2[2]*.007,-.003,-w*d2[0]*.007])],[.0030,.0020,.0004],4),dk,leg)
            leg+=1
    if hi:   # bristles along the flanks and on the back
        N=int(2600*q['hair'])
        rn=np.random.RandomState(seed+7);bd=[o for o in O if o[0] in('ab','th','hd')]
        for _ in range(N):
            tg,V,F,c,l=bd[rn.randint(len(bd))];f=F[rn.randint(len(F))];w=rn.dirichlet((1,1,1));p=V[f].T@w;nn=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]]);nn/=np.linalg.norm(nn)+1e-12
            if abs(nn[2])>.7 or nn[1]<-.3:continue
            ln=rn.uniform(.008,.022)*(1.3 if kind=='oni' else 1);d=nn*.7+np.array([0,0,-.75])+rn.normal(size=3)*.18;d/=np.linalg.norm(d);A('hair',tube([p,p+d*ln],[.0010,.0002],3),dk*.9 if rn.rand()<.6 else lit*.7)
    return O
