# avg.py <names..>: x/<name>.npz -> out/av_<id>.bin.gz (geometry)
import numpy as np,struct,gzip,json,sys,os,zlib
from ids import ID
os.makedirs('out',exist_ok=True);MO=['blink','smile','open','up','down','sad','teeth']
from atl import RECT  # where body/head/hair sit in the picture
def apron(p0,w0,t0,put):
    rg=np.random.RandomState(1);ar=np.linalg.norm(np.cross(p0[t0[:,1]]-p0[t0[:,0]],p0[t0[:,2]]-p0[t0[:,0]]),axis=1);j=rg.choice(len(t0),30000,p=ar/ar.sum());b=rg.dirichlet([1,1,1],30000);p=(p0[t0[j]]*b[...,None]).sum(1);w=(w0[t0[j]]*b[...,None]).sum(1)
    # a waist apron: hangs from the belt over whatever is below
    ok=w[:,5:13].sum(1)<.2;q=p[ok];R_,Cc=11,15;ys=np.linspace(.965,.50,R_);G=np.zeros((R_,Cc,3))
    for i,y in enumerate(ys):
        s=q[(np.abs(q[:,1]-y)<.035)];a=np.linspace(-1.18,1.18,Cc)
        # the outline of the body here, its hollows bridged
        th=np.linspace(-np.pi,np.pi,73);sup=np.array([(s[:,0]*np.sin(t)+(s[:,2])*np.cos(t)).max() for t in th])
        for j,t in enumerate(a):
            d=np.array([np.sin(t),np.cos(t)]);dn=np.sin(th)*d[0]+np.cos(th)*d[1];o=dn>.05;r=(sup[o]/dn[o]).min()+.010+.004*i/R_;G[i,j]=[d[0]*r,y,d[1]*r]
    for i in range(1,R_):G[i,:,2]=np.maximum(G[i,:,2],G[i-1,:,2]*.55+G[i,:,2]*.45)
    for _ in range(2):G[1:-1]=(G[:-2]+2*G[1:-1]+G[2:])/4
    N_=np.cross(np.gradient(G,axis=0),np.gradient(G,axis=1));N_*=np.sign((N_[...,2:3]*1).sum()) or 1;N_/=np.linalg.norm(N_,axis=2,keepdims=True)
    P=G.reshape(-1,3);V=N_.reshape(-1,3);W=np.zeros((len(P),21));leg=np.clip((.90-P[:,1])/.16,0,1)*.88;L=np.clip(.5+P[:,0]/.16,0,1);W[:,0]=1-leg;W[:,14]=leg*L;W[:,13]=leg*(1-L);T=[]
    kn=np.clip((.50-P[:,1]+.03)/.10,0,.4)
    for i in range(R_-1):
        for j in range(Cc-1):x=i*Cc+j;T+=[(x,x+Cc,x+1),(x+1,x+Cc,x+Cc+1)]
    # the string round the back
    s=q[np.abs(q[:,1]-.95)<.03];b0=len(P);an=np.linspace(1.1,2*np.pi-1.1,20);th=np.linspace(-np.pi,np.pi,73);sup=np.array([(s[:,0]*np.sin(t)+s[:,2]*np.cos(t)).max() for t in th]);pp=[];nn=[]
    for t in an:
        d=np.array([np.sin(t),np.cos(t)]);dn=np.sin(th)*d[0]+np.cos(th)*d[1];o=dn>.05;r=(sup[o]/dn[o]).min()+.010
        for y in(.965,.935):pp.append([d[0]*r,y,d[1]*r]);nn.append([d[0],0,d[1]])
    for i in range(19):x=b0+2*i;T+=[(x,x+1,x+2),(x+2,x+1,x+3)]
    P=np.r_[P,pp];V=np.r_[V,nn];w2=np.zeros((len(pp),21));w2[:,0]=1;W=np.r_[W,w2];n_=len(P);bi=np.argsort(-W,1)[:,:4];bw=np.take_along_axis(W,bi,1);bq=np.round(bw*255).astype(int);bq[:,0]+=255-bq.sum(1);bi[bq==0]=0
    return dict(n=n_,p=put(np.round(P*32767/2.2).astype('<i2')),q=put(np.round(V*127).astype('i1')),b=put(bi.astype('u1')),w=put(bq.astype('u1')),i=put(np.array(T).ravel().astype('<u2')))
# bones 21..50: right then left hand, thumb to little finger, three joints each
def fingers(d,H):
    W=H['WT'][d['0v']].copy();F=H['FW'][d['0v']];tot=H['WT'].sum(1)
    for s,(ha,fi,f2) in enumerate(((9,11,19),(10,12,20))):
        W[:,fi]=W[:,f2]=0;W[:,ha]=np.maximum(0,W[:,ha]-F[:,s*15:s*15+3].sum(1))
    W=np.c_[W,F];d['0w']=W;h=np.nonzero(W[:,[9,10]+list(range(21,51))].sum(1)>.02)[0];p=d['0p'][h]
    for l in'12':
        w=np.c_[d[l+'w'],np.zeros((len(d[l+'w']),30))];q=np.nonzero(w[:,[9,10,11,12,19,20]].sum(1)>.25)[0]
        for i in q:
            o=np.argsort(((p-d[l+'p'][i])**2).sum(1))[:1];w[i]=W[h[o]].mean(0)
        w[:,[11,12,19,20]]=0;d[l+'w']=w
def pack(name):
    d=np.load(f'x/{name}.npz');blob=bytearray();J={'l':[]}
    sys.path.insert(0,'.');import face;face.adapt(name,d:=dict(d));H=np.load(f'x/{name}.hand.npz');assert len(H['WT'])>d['0v'].max();w21=d['0w'];fingers(d,H);J['fj']=np.round(H['J'],4).tolist();J['fr']=np.round(H['R'],4).tolist();J['fx']=np.round(H['AX'],4).tolist()
    def put(a):
        while len(blob)%4:blob.append(0)
        o=len(blob);blob.extend(a.tobytes());return[o,int(a.size)]
    for l in'012':
        p,n,uv,k,w,t=(d[l+x] for x in('p','n','uv','k','w','t'));cr=d['crop']
        U=np.empty_like(uv)
        for kk in(0,1,2):
            m=k==kk;x0,y0,x1,y1=RECT[kk];q=uv[m]
            if kk==2:q=(q-cr[:2])/(cr[2:]-cr[:2])
            q=np.clip(q,.0,1.);U[m]=np.c_[x0+(x1-x0)*q[:,0],1-(y1-(y1-y0)*q[:,1])]
        hd=(k[t]>0).all(1)&(p[t][:,:,1].min(1)>1.425);
        # corners: trunk first, head after, so that one's own head can be left out
        t=np.r_[t[~hd],t[hd]];nb=int((~hd).sum());o=np.zeros(len(p),int)-1;seq=[]
        u,ix=np.unique(t.ravel(),return_index=True);seq=u[np.argsort(ix)];o[seq]=np.arange(len(seq));t=o[t];p,n,U,w=p[seq],n[seq],U[seq],w[seq]
        n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);bi=np.argsort(-w,1)[:,:4];bw=np.take_along_axis(w,bi,1);bw/=bw.sum(1,keepdims=True);bq=np.round(bw*255).astype(int);bq[:,0]+=255-bq.sum(1);bi[bq==0]=0
        e=dict(n=len(p),nb=nb*3,p=put(np.round(p*32767/2.2).astype('<i2')),q=put(np.round(n*127).astype('i1')),u=put(np.round(np.clip(U,0,1)*65535).astype('<u2')),b=put(bi.astype('u1')),w=put(bq.astype('u1')),i=put(t.ravel().astype('<u2')))
        if l=='0':
            M=np.stack([d['m_'+m][seq] for m in MO]);h=np.nonzero(np.abs(M).max((0,2))>2e-5)[0];h0=int(h.min());e['h0']=h0;e['m']=put(np.round(np.clip(M[:,h0:]/.05,-1,1)*32767).astype('<i2'))
        J['l'].append(e)
    st=json.load(open(f'x/{name}.json'));J['st']=[round(st[k],3) for k in('top','pan','hair')]
    p,k,w,uv=d['0p'],d['0k'],w21,d['0uv'];ey=d['eye'].mean(0);m=(np.abs(p[:,1]-ey[1])<.012)&(k==1)&(uv[:,1]>.45);fr=m&(np.abs(np.abs(p[:,0])-.033)<.010)
    J['eye']=[round(float(ey[1]),4),round(float(p[fr,2].max()),4),round(float(np.abs(p[m&(p[:,2]>.0)&(p[:,2]<.06),0]).max()),4)];c=(np.abs(p[:,0])<.09)&(p[:,1]>1.2)&(p[:,1]<1.36)&(w[:,5:13].sum(1)<.3);J['ch']=round(float(p[c,2].max()),4)
    if ID[name] in('m11','f8','f1','m8'):J['ap']=apron(p,w,d['0t'],put)
    h=json.dumps(J,separators=(',',':')).encode();h+=b' '*(-len(h)%4);b=struct.pack('<I',len(h))+h+bytes(blob);f=f'out/av_{ID[name]}.bin.gz';open(f,'wb').write(gzip.compress(b,9,mtime=0));print(name,ID[name],[(e['n'],e['i'][1]//3) for e in J['l']],os.path.getsize(f)//1024,'KB')
for n in sys.argv[1:]:pack(n)
