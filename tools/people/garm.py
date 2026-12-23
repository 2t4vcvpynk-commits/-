import sys,time;from cloth2 import *
SX_=sys.argv[1];names=sys.argv[2:]
BODY=dict(m=macro(0,0,.1,-.1,.8),f=macro(1,0,-.2,-.35,.85))
import os
if not os.path.exists(f'X{SX_}.npy'):np.save(f'X{SX_}.npy',fit(shape(BODY[SX_])))
import form as Fo
X=np.load(f'X{SX_}.npy');B0=bodym(X);fem=SX_=='f';_a=B0[2][:,5:13].sum(1);B=(Fo.form(B0[0],_a),*B0[1:])
NOARM=[f for f in B[1] if _a[list(f)].mean()<.3]
UP=np.array([0,1.,0]);u=A_.u
def cuff(v):return [((s*(A_.a[0]+u[0]*v),A_.a[1]+u[1]*v,0),(s*u[0],u[1],0),s) for s in(1,-1)]
def hem(y):return [((0,y,0),(0,-1,0),0)]
def neck(yb,yf):return [((0,yb,-.07),tuple(nz3(np.array([0,.14,(yb-yf)]))),None)]   # tilted: high behind, low in front
def nz3(v):return v/np.linalg.norm(v)
def top(y0,v1,ky=1.53):
    def f(c,arm):
        if arm>.5:return A_.v(c)<v1+.03
        return c[1]>y0-.03 and c[1]<ky
    return f
def pn(Q,arm,yb=1.44,cuffv=None,hemy=None,w=1.):
    p=np.where((Q[:,1]>1.36)&(np.hypot(Q[:,0],Q[:,2]-ZN)<.100),1.,0.)
    if cuffv:p=np.maximum(p,np.where((arm>.5)&(A_.v(Q)>cuffv),w,0))
    if hemy:p=np.maximum(p,np.where((arm<.5)&(Q[:,1]<hemy),w,0))
    return p
COL=[(B[0],B[1])];COL0=[(B0[0],[f for f in B0[1] if _a[list(f)].mean()<.3])]
def under(n):d=np.load(f'g_{SX_}_{n}.npz');return (d['P'],[tuple(map(int,t)) for t in d['F']])
def ar(v0,r0,r1,v1=.5):   # sleeve: how far the cloth stands off so that the tube has radius r0..r1
    def f(Q):
        v=A_.v(Q);q=np.stack([np.abs(Q[:,0]),Q[:,1],Q[:,2]],1)-A_.a;d=q-np.outer(v,u);R=np.linalg.norm(d,axis=1);return np.clip(np.interp(v,[v0,v1],[r0,r1])-R,.004,.06)
    return f
def tor(top,waist,hem_,y1=1.36,yw=1.10,yh=.90):return lambda Q:np.interp(Q[:,1],[yh,yw,y1],[hem_,waist,top])
def two(t,s):
    g=lambda Q:1-.80*sst(1.335,1.41,Q[:,1])
    return lambda Q,a:g(Q)*np.where(a>.5,s(Q)*sst(-.02,.06,A_.v(Q))+t(Q)*(1-sst(-.02,.06,A_.v(Q))),t(Q))
def leg(prof,e=.006):   # prof: (y, radius)
    ys=[p[0] for p in prof][::-1];rs=[p[1] for p in prof][::-1]
    def f(Q,a):
        t=np.clip((.89-Q[:,1])/.82,0,1);R=np.hypot(np.abs(Q[:,0])-.088-.010*t,Q[:,2]+.004+.008*t);w=sst(.86,.74,Q[:,1]);return e*(1-w)+w*np.clip(np.interp(Q[:,1],ys,rs)-R,.004,.12)
    return f
def legs(y1,y0=.03):return lambda c,arm:arm<.5 and y0<c[1]<y1
WB=lambda Q:np.where(Q[:,1]>.965,1.,0.)
R1=(.084,.064,.084);R2=(.070,.058,.066)
S=dict(
 tee=lambda:go(top(.86,.175),two(tor(.006,.026,.020),ar(0,.056,.078,.175)),hem(.865)+cuff(.175),dict(grow=.016,bend=3),lambda Q,a:pn(Q,a,1.435),R1),
 knit=lambda:go(top(.87,.52),two(tor(.008,.030,.022),ar(0,.057,.045)),hem(.875)+cuff(.515),dict(grow=.030,bend=5),lambda Q,a:pn(Q,a,1.435,.49),R1),
 shirt=lambda:go(top(.83,.53),two(tor(.007,.028,.022),ar(0,.056,.044)),hem(.84)+cuff(.535),dict(grow=.024,bend=3),lambda Q,a:pn(Q,a,1.45,.50),R2),
 tuck=lambda:go(top(.95,.53),two(tor(.006,.026,.018),ar(0,.056,.044)),hem(.965)+cuff(.535),dict(grow=.028,bend=3),lambda Q,a:pn(Q,a,1.45,.50,.985),R2),
 stuck=lambda:go(top(.95,.17),two(tor(.006,.026,.018),ar(0,.057,.078,.175)),hem(.965)+cuff(.175),dict(grow=.028,bend=3),lambda Q,a:pn(Q,a,1.45,None,.985),R2),
 hoodie=lambda:go(top(.88,.52),two(tor(.016,.040,.030),ar(0,.064,.052)),hem(.885)+cuff(.515),dict(grow=.036,bend=9,stiff=12),lambda Q,a:pn(Q,a,1.44,.485,.915),R1),
 blouson=lambda:go(top(.89,.53),two(tor(.014,.038,.028),ar(0,.063,.050)),hem(.895)+cuff(.525),dict(grow=.034,bend=8,stiff=12),lambda Q,a:pn(Q,a,1.45,.495,.925),R2),
 jacket=lambda:go(top(.79,.515),two(tor(.014,.022,.024),ar(0,.060,.052)),hem(.80)+cuff(.515),dict(grow=.018,bend=10,stiff=20),lambda Q,a:pn(Q,a,1.44),R1),
 cardi=lambda:go(top(.855,.515),two(tor(.012,.030,.028),ar(0,.060,.048)),hem(.865)+cuff(.515),dict(grow=.026,bend=5),lambda Q,a:pn(Q,a,1.44,.495),R1),
 slacks=lambda:go(legs(1.02),leg([(.80,.100),(.45,.088),(.05,.086)]),hem(.045)+[((0,1.0,0),(0,1,0),None)],dict(grow=.018,bend=5,stiff=14),lambda Q,a:WB(Q)),
 jeans=lambda:go(legs(1.02),leg([(.80,.092),(.45,.074),(.05,.070)],.004),hem(.050)+[((0,.99,0),(0,1,0),None)],dict(grow=.032,bend=6,stiff=18),lambda Q,a:WB(Q)),
 wide=lambda:go(legs(1.02),leg([(.80,.112),(.45,.128),(.05,.135)],.008),hem(.035)+[((0,1.0,0),(0,1,0),None)],dict(grow=.02,bend=2),lambda Q,a:WB(Q)),
 sweat=lambda:go(legs(1.02),leg([(.80,.108),(.45,.090),(.12,.078),(.07,.045)],.010),hem(.075)+[((0,1.0,0),(0,1,0),None)],dict(grow=.04,bend=3),lambda Q,a:np.maximum(WB(Q),(Q[:,1]<.10)*1.)),
 trunks=lambda:go(legs(1.0,.62),leg([(.80,.105),(.66,.118)],.007),hem(.67)+[((0,.985,0),(0,1,0),None)],dict(grow=.035,bend=1.5),lambda Q,a:WB(Q)),
 skirt=lambda:skirt(),
 gi=lambda:go(top(.74,.40),two(tor(.014,.022,.034,yh=.76),ar(0,.064,.110,.40)),hem(.75)+cuff(.40),dict(grow=.03,bend=5),lambda Q,a:np.maximum(pn(Q,a,1.445),((np.abs(Q[:,1]-1.01)<.012)&(a<.5))*1.),R1),
)
def go(pick,ease,cuts,kw,pin,ring=None,merge=.013):
    low=ring is None;C=COL0 if low else COL+([under('skirt')] if fem and NAME in('cardi','knit') and os.path.exists(f'g_{SX_}_skirt.npz') else [])
    Q,Fg,a,bd=build(X,B0 if low else B,pick,ease,cuts,merge,ring=ring);R=drape(Q,Fg,C,pin=pin(Q,a),**kw);return R,Fg,a,bd
def skirt(y1=.985,y0=.36,n=132,m=62):
    th=np.linspace(0,2*np.pi,n,endpoint=False);bv=BVHTree.FromPolygons([Ve(p) for p in COL0[0][0]],COL0[0][1]);Q=[]
    r0=[]
    for t in th:
        d=Ve((np.sin(t),0,np.cos(t)));h=bv.ray_cast(Ve((0,y1,-.004))+d*.5,-d,.6);r0.append(.5-h[3]+.004)
    r0=np.array(r0);hip=np.maximum(r0,.136+.012*np.abs(np.sin(th)))
    for i in range(m):
        q=i/(m-1);y=y1+(y0-y1)*q;r=r0*(1-min(1,q*6))+min(1,q*6)*(hip*1.0+q*.055)+.010*np.sin(th*11)*min(1,q*2);Q+=[(np.sin(t)*r[k],y,np.cos(t)*r[k]-.004) for k,t in enumerate(th)]
    Q=np.array(Q);Fg=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(m-1) for j in range(n)];a=np.zeros(len(Q));pin=np.zeros(len(Q));pin[:n*2]=1
    R=drape(Q,Fg,COL0,pin=pin,grow=.0,bend=.5,frames=40);bd=np.zeros(len(Q),bool);bd[:n]=bd[-n:]=1;return R,Fg,a,bd
for n in names:
    t=time.time();NAME=n
    R,Fg,a,bd=S[n]();np.savez(f'g_{SX_}_{n}.npz',P=R,F=np.array([(f[0],f[i],f[i+1]) for f in Fg for i in range(1,len(f)-1)]),arm=a,bd=bd);print(SX_,n,len(R),round(time.time()-t),flush=True)
