# lofted shoes (one foot, +x side) and women's flats grown from the foot itself
import sys;sys.argv=[sys.argv[0]]+sys.argv[1:];from parts import *
ip=lambda z,a,b:np.interp(z,a,b)
def one(kind,sc,wd):
    Z=np.array([-.086,-.084,-.076,-.060,-.040,-.015,.010,.035,.060,.085,.110,.135,.158,.176,.188,.194]);lt=kind=='leather'
    hw=ip(Z,[-.086,-.076,-.05,0,.05,.10,.135,.165,.185,.194],[.004,.022,.034,.0345,.037,.0465,.0475,.040 if not lt else .036,.024 if not lt else .020,.004])*wd
    h=ip(Z,[-.086,-.078,-.05,-.02,.02,.05,.08,.11,.14,.17,.188,.194],[.055,.082,.098,.100,.098,.090,.076,.064,.056,.050,.040,.026] if not lt else [.050,.072,.086,.090,.090,.084,.072,.058,.047,.040,.032,.020])
    st=ip(Z,[-.086,-.03,.03,.10,.194],[.032,.031,.026,.022,.026] if not lt else [.026,.026,.012,.010,.013]);cx=ip(Z,[-.086,0,.08,.14,.194],[0,0,.002,.0,-.008]);R=[];K=[];role=[];n=15
    for z,w,hh,s,c in zip(Z,hw,h,st,cx):
        e=[];k=[]
        for j in range(n):
            f=math.pi*j/(n-1);ex=.62 if z<.06 else .75;x=-math.cos(f);x=np.sign(x)*abs(x)**.8;y=s*.7+(hh-s*.7)*math.sin(f)**ex;q=(.96 if j in(0,n-1) else 1.0)
            e.append((c+x*w*q*(1-.16*max(0,(y-.05)/.05)*(z<.05)),y,z));k.append(.62+.38*sst(0,.35,math.sin(f)) if not lt else .7+.3*sst(0,.3,math.sin(f)))
        R.append(e);K.append(k)
    up=loft(R,'shoe',W=lambda P:np.eye(19)[np.full(len(P),0)],k=K)
    # what sits on the instep: tongue and laces / toe cap seam
    ex_=[]
    P=up['P'].reshape(len(Z),n,3);ro=up['role'].reshape(len(Z),n).copy();kk=up['k'].reshape(len(Z),n)
    if lt:kk[(Z>.125)&(Z<.140)]*=.72
    else:ro[(Z>.0)&(Z<.10)][:,5:10]=ROLE.index('trim')
    up['role']=ro.ravel();up['k']=kk.ravel()
    lace=[]
    for a in(.018,.038,.058,.078,.096) if not lt else(.03,.048,.066):
        hh=ip(a,Z,h)+.0025;w=.017;q=[[(sx*w,hh-.0045*abs(sx)**2+dy,a+dz+.004*sx) for sx in(-1,-.4,.4,1)] for dy,dz in((-.002,-.0035),(.0016,-.002),(.0016,.002),(-.002,.0035))];lace.append(loft(q,'white' if not lt else 'dark',W=lambda P:np.eye(19)[np.full(len(P),0)],L=0))
    for l in lace:
        if l['N'][:,1].sum()<0:l['T']=l['T'][:,::-1];l['N']=-l['N']
    # sole: a rim that stands out a little, and a heel block for leather shoes
    m=26;ths=np.linspace(0,2*np.pi,m,endpoint=False);zz=.054+.143*np.cos(ths);hwz=ip(zz,Z,hw)+.0035;sg=np.sign(np.sin(ths))*np.minimum(1,np.abs(np.sin(ths))*6);pl=np.stack([ip(zz,Z,cx)+sg*hwz,zz],1);top_=ip(zz,Z,st);bot=np.where(zz>.02,0,0)*1.0+ip(zz,[-.09,-.02,-.012,.10,.17,.2],[0,0,.0 if not lt else .008,0,.004,.013])
    rows=[[(c[0]-math.copysign(.006,c[0]),y,c[1]) for c,y in zip(pl,top_+.001)],[(c[0],y,c[1]) for c,y in zip(pl,top_)],[(c[0]*1.02,(y+b)/2,c[1]*1.0) for c,y,b in zip(pl,top_,bot)],[(c[0],b+.001,c[1]) for c,b in zip(pl,bot)],[(0+ip(c[1],Z,cx)*.5,b,.054+(c[1]-.054)*.2) for c,b in zip(pl,bot)]]
    so=loft(rows,'sole',W=lambda P:np.eye(19)[np.full(len(P),0)],k=[.7,1,.95,.7,.5],closed=True);c0=np.array([0,.02,.05]);
    if ((so['P']-c0)*so['N']).sum()<0:so['T']=so['T'][:,::-1];so['N']=-so['N']
    if up['N'][:,1].sum()<0:up['T']=up['T'][:,::-1];up['N']=-up['N']
    o=[up,so]+lace
    for r in o:r['P']=r['P']*[sc,sc**.5,sc]
    return o
def pair(l,yaw=.10):
    o=[]
    for s in(1,-1):
        for r in l:
            q=dict(r);P=r['P'].copy();N=r['N'].copy();c,t=math.cos(yaw),math.sin(yaw);rt=lambda A:np.stack([A[:,0]*c+A[:,2]*t,A[:,1],-A[:,0]*t+A[:,2]*c],1);P=rt(P);N=rt(N);P[:,0]+=.090;P[:,2]-=.010
            if s<0:P[:,0]*=-1;N[:,0]*=-1;q['T']=r['T'][:,::-1]
            q['P'],q['N']=P,N;W=np.zeros((len(P),19));W[:,BN['anL' if s>0 else 'anR']]=1;q['W']=W;o.append(q)
    return o
def flats():
    ff=[f for f in Fb_ if ARMB[list(f)].mean()<.5 and P_[list(f)][:,1].mean()<.085];gv=sorted({j for f in ff for j in f});ix={v:k for k,v in enumerate(gv)};P=P_[gv];N=NB[gv];T=fan([tuple(ix[j] for j in f) for f in ff]);ax=np.abs(P[:,0])-.095
    # close the toes together
    Q=P+N*.0045;nb=[set() for _ in Q]
    for t in T:
        for a in range(3):nb[t[a]].add(t[(a+1)%3]);nb[t[(a+1)%3]].add(t[a])
    nb=[np.array(list(s)) for s in nb]
    for _ in range(14):A=np.array([Q[a].mean(0) for a in nb]);w=(sst(.04,.09,P[:,2])*.6)[:,None];Q=Q*(1-w)+A*w
    Q[:,1]=np.maximum(Q[:,1]+.006,.010);op=np.interp(Q[:,2],[-.07,-.05,-.02,.05,.085,.12],[.062,.058,.034,.030,.036,.09]);keep=(Q[T].mean(1)[:,1]<op[T].mean(1));T=T[keep];Q,T=decim(Q,T,900)
    r=rec(Q,T,np.eye(19)[np.where(Q[:,0]>0,BN['anL'],BN['anR'])],role='shoe');o=[r]
    for s in(1,-1):
        e=[]
        for y,k in((.022,1.),(.0,.92)):e.append([(s*.094+math.cos(a)*.024*k,y,-.030+math.sin(a)*.026*k) for a in np.linspace(0,2*np.pi,14,endpoint=False)])
        h=loft(e,'sole',W=lambda P,s=s:np.eye(19)[np.full(len(P),BN['anL' if s>0 else 'anR'])],closed=True)
        if ((h['P']-h['P'].mean(0))*h['N']).sum()<0:h['T']=h['T'][:,::-1];h['N']=-h['N']
        o.append(h)
    return o
f=f'p_{SX}.pkl';D=pickle.load(open(f,'rb'));sc,wd=(1.,1.) if not fem else (.88,.93)
D['sneaker']=pair(one('sneaker',sc,wd));D['leather']=pair(one('leather',sc,wd))
if fem:D['flat']=flats()
pickle.dump(D,open(f,'wb'));print({n:sum(len(r['T']) for r in D[n]) for n in('sneaker','leather')+(('flat',) if fem else())})
