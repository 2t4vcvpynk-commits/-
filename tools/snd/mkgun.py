# gun.mp3 from real gunshots (CC0, OpenGameArt) : close reports, tails for street and room, a far one
import wave,numpy as np,sys,json
D=sys.argv[1]+'/';sr=44100;rng=np.random.default_rng(7)
def rd(n):
    w=wave.open(D+n+'.wav');return np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768.
S={n:rd(n) for n in['g1','g2','g3','g4','r1','r2','r3','r4']}
def N(t):return int(round(t*sr))
def flt(a,lo=0,hi=1e9,o=2):
    n=len(a);m=1<<int(np.ceil(np.log2(n*2)));F=np.fft.rfft(a,m);f=np.fft.rfftfreq(m,1/sr);g=np.ones(len(f))
    if lo:g*=1/np.sqrt(1+(lo/np.maximum(f,1e-3))**(2*o))
    if hi<1e8:g*=1/np.sqrt(1+(f/hi)**(2*o))
    return np.fft.irfft(F*g,m)[:n]
def pit(a,r):
    x=np.arange(0,len(a)-2,r);i=x.astype(int);f=x-i;return a[i]*(1-f)+a[i+1]*f
def ev(n,t,d,nx=None):
    a=S[n];i=N(t);w=a[max(0,i-N(.012)):i+N(.02)];j=max(0,i-N(.012))+np.argmax(abs(w)>.22*abs(w).max());j=max(0,j-22);e=a[j:j+N(d)].copy()
    if nx:e=e[:max(1,N(nx)-j-N(.012))]
    e=np.pad(e,(0,N(d)-len(e)));k=N(.02);e[:22]*=np.linspace(0,1,22);return e/abs(e).max()
E=[ev('g1',.0044,.6),ev('g1',2.0473,.6),ev('g1',3.4262,.6),ev('g2',.004,.6),ev('g2',.6964,.6),ev('g2',1.4108,.6),ev('g2',2.1172,.55),ev('g2',2.7996,.5),ev('g3',.004,.6),ev('g3',.7044,.6),ev('g4',.457,.33),ev('g4',.8141,.4),ev('g4',1.2532,.33)]
def fit(a,n):return np.pad(a,(0,max(0,n-len(a))))[:n]
def add(o,a,t=0,g=1):
    i=N(t);n=min(len(o)-i,len(a))
    if n>0:o[i:i+n]+=a[:n]*g
def crack(k=1):
    n=N(.03);t=np.arange(n)/sr;w=flt(rng.standard_normal(n)*np.exp(-t/.0022),2200);w/=abs(w).max();q=np.zeros(n);m=N(.0009);q[:m]=np.linspace(1,-1,m);return w*.75*k+flt(q,300)*.7
def thump(f0,f1,d,h=0):
    n=N(d*2.2);t=np.arange(n)/sr;f=f1+(f0-f1)*np.exp(-t/(d*.28));p=2*np.pi*np.cumsum(f)/sr;return np.sin(p)*np.exp(-t/(d*.42))*np.minimum(1,t/.0012)
def clat(k): # the bolt going back and home, out of recorded reloads
    s,t,d=[('r2',.898,.05),('r2',1.0556,.05),('r1',.2155,.045),('r4',.0,.06)][k%4];a=S[s];i=N(t);a=a[max(0,i-60):i+N(d)].copy();a=flt(a,900,9500);a*=np.exp(-np.arange(len(a))/sr/.016);return a/abs(a).max()
def shape(o,drive,end,peak=.93):
    o=flt(o,45);o=o+.75*flt(o,1500,9000);o=np.tanh(o/abs(o).max()*drive)/np.tanh(drive);k=N(.12);n=N(end);o=o[:n];o[-k:]*=np.linspace(1,0,k)**1.6;return o/abs(o).max()*peak
def comp(a): # brings the body up under the crack, the way a microphone close to it is overrun
    e=np.abs(a);r=np.exp(-1/(sr*.030));g=np.empty_like(e);v=0
    for i,x in enumerate(e):
        v=x if x>v else v*r+x*(1-r);g[i]=v
    return a*np.minimum(1,(.10/np.maximum(g,1e-3))**.42)*1.0
out={}
AK=[(0,8,1.02),(1,9,.97),(2,3,1.00),(8,5,1.04),(9,0,.95),(3,1,.99)]
for i,(a,b,r) in enumerate(AK):
    o=np.zeros(N(.62));A=comp(E[a]);A/=abs(A).max();B=flt(pit(E[b],.72*r),70,1500);B=comp(B);B/=abs(B).max()
    add(o,pit(A,r*.93));add(o,B,.0006,.95);add(o,crack(),0,.75);add(o,thump(215*r,78,.085),.0005,.62)
    add(o,flt(E[(a+4)%10],500,5200),.009,.22);add(o,clat(i),.046,.20);add(o,clat(i+1),.083,.15)
    out['ak%d'%i]=shape(o,2.6,.40)
for i,(a,b,r) in enumerate([(10,3,1.1),(11,4,1.05),(12,6,1.13)]):
    o=np.zeros(N(.5));A=comp(E[a]);A/=abs(A).max();add(o,pit(A,r));add(o,crack(.8),0,.6);B=flt(pit(E[b],.9*r),110,2200);add(o,B/abs(B).max(),.0004,.7);add(o,thump(260,110,.055),0,.42);add(o,clat(i+2),.040,.14);out['ps%d'%i]=shape(o,2.1,.32)
for i,(a,b,r) in enumerate([(0,1,.66),(2,8,.70)]):
    o=np.zeros(N(1.1));A=comp(E[a]);A/=abs(A).max();add(o,pit(A,r));B=flt(pit(E[b],.5*r/.66),45,900);B=comp(B);add(o,B/abs(B).max(),.001,1.1);add(o,crack(),0,.6);add(o,thump(140,46,.17),0,.95);add(o,flt(pit(E[b],r),300,4000),.013,.35);out['hv%d'%i]=shape(o,3.0,.85)
def conv(a,b):
    n=len(a)+len(b);m=1<<int(np.ceil(np.log2(n)));return np.fft.irfft(np.fft.rfft(a,m)*np.fft.rfft(b,m),m)[:n]
def street(seed,L=2.1): # houses on both sides answer one after another, duller each time, then the whole town
    r=np.random.default_rng(seed);h=np.zeros(N(L));t=np.arange(len(h))/sr
    for k,(d,g,c) in enumerate([(.062,.55,5200),(.105,.42,4200),(.171,.50,3300),(.238,.30,2700),(.335,.33,2000),(.462,.22,1500),(.640,.15,1100),(.870,.09,800)]):
        d*=r.uniform(.93,1.08);n=N(.030+.05*k/7*1.6);w=r.standard_normal(n)*np.exp(-np.arange(n)/n*3.2);w=flt(w,120,c);add(h,w/np.sqrt((w**2).sum()),d,g)
    f=r.standard_normal(len(h));lp=np.zeros(len(h))
    for lo,hi,tc,g in [(1600,4200,.16,.35),(500,1600,.34,.6),(120,500,.55,.8)]:lp+=flt(f,lo,hi)*np.exp(-t/tc)*g
    lp*=np.minimum(1,t/.05);lp/=np.sqrt((lp**2).sum());return h+lp*.62
def room(seed,L=.75):
    r=np.random.default_rng(seed);t=np.arange(N(L))/sr;f=r.standard_normal(len(t));h=np.zeros(len(t))
    for lo,hi,tc,g in [(2500,8000,.050,.55),(700,2500,.085,.9),(140,700,.12,1.0)]:h+=flt(f,lo,hi)*np.exp(-t/tc)*g
    h[:N(.004)]=0;h/=np.sqrt((h**2).sum())
    for d,g in[(.0052,.5),(.0091,.42),(.0137,.35),(.0212,.3)]:h[N(d*r.uniform(.9,1.1))]+=g*r.choice([-1,1])
    return h
def fin(a,end,peak):a=a[:N(end)];k=N(end*.35);a[-k:]*=np.linspace(1,0,k)**2;return a/abs(a).max()*peak
for i,(e,s) in enumerate([(0,3),(9,11)]):
    src=out['ak%d'%i][:N(.16)];out['ot%d'%i]=fin(np.tanh(conv(flt(src,80),street(s))*1.1),1.75,.62)
    out['rm%d'%i]=fin(np.tanh(conv(src,room(s))*1.0),.62,.70)
o=np.zeros(N(1.4));add(o,flt(conv(out['ak2'][:N(.12)],street(5)),90,1100),0,1);B=flt(out['ak2'],70,1500);add(o,B/abs(B).max(),0,.8*abs(o).max());out['fr0']=fin(o,1.3,.8)
for i in range(3): # a steel case on the ground: a few stiff modes, two touches
    n=N(.26);t=np.arange(n)/sr;a=np.zeros(n)
    for d,g in[(0,1),(.062+.02*i,.45),(.10+.03*i,.22)]:
        m=n-N(d);tt=t[:m];q=sum(np.sin(2*np.pi*f*(1+.04*i)*tt+p)*np.exp(-tt/tc)*w for f,tc,w,p in[(3180,.018,.5,.3),(4870,.030,1,1.1),(7420,.022,.7,2),(10350,.012,.4,.2)]);q+=flt(rng.standard_normal(m)*np.exp(-tt/.0012),1500)*.5;a[N(d):]+=q*g
    out['cs%d'%i]=a/abs(a).max()*.5
gap=.05;pos=.12;buf=[np.zeros(N(pos))];buf[0][N(.02):N(.02)+30]=.9;X={}
for k,a in out.items():X[k]=[round(pos,4),round(len(a)/sr,4)];buf+=[a,np.zeros(N(pos+len(a)/sr+gap)-N(pos)-len(a))];pos+=len(a)/sr+gap
b=np.concatenate(buf);w=wave.open(D+'gun.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(b,-1,1)*32767).astype('<i2').tobytes());w.close()
G={}
for k,v in X.items():G.setdefault(k[:-1],[]).append(v)
json.dump(G,open(D+'gun.json','w'));print(len(b)/sr,json.dumps(G,separators=(',',':')))
for k in['ak0','ak3','ps0','hv0','ot0','rm0','fr0']:
    a=out[k];e=[(20*np.log10(np.sqrt((a[N(t):N(t+d)]**2).mean()+1e-9))).round(1).item() for t,d in[(0,.005),(.005,.015),(.02,.03),(.05,.05),(.1,.1),(.2,.1)]];F=abs(np.fft.rfft(fit(a,N(.4))))**2;f=np.fft.rfftfreq(N(.4),1/sr);T=F.sum();print(k,e,{h:int(100*F[(f>=l)&(f<h)].sum()/T) for l,h in[(0,150),(150,500),(500,1500),(1500,5000),(5000,20000)]})
