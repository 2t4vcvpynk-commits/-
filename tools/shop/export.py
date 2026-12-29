import bpy,numpy as np,json,struct,gzip,time
from mathutils.bvhtree import BVHTree
from mathutils import Vector
t0=time.time();O='/home/user/-/public/onope/shop/';SH=__import__('os').environ['SH'];SCL={'edt':48,'eds':70}[SH] if SH in('edt','eds') else 40 if SH[:2]=='ed' else 30 if (SH[:2] in('pl','tr','vb') or SH in('krm','krh')) else 15;WD='w/'+SH+'/';import os;os.makedirs(O,exist_ok=True)
Z=np.load(WD+'m.npz');k=np.load(WD+'keep.npz')['k'];lm=np.load(WD+'lm.npy')
# a print with one of its two triangles culled gets it back (light: mirrored from the other one)
_o=Z['o'];_p=np.nonzero((Z['x']==10)&(Z['q'][:,4]==0))[0];_k=np.nonzero(k)[0];_r=np.full(len(k),-1);_r[_k]=np.arange(len(_k));_n=np.bincount(_o);_add=[]
_by={}
for i in _p:_by.setdefault(_o[i],[]).append(i)
for ob,L in _by.items():
    if len(L)!=2 or _n[ob]!=2 or k[L[0]]==k[L[1]]:continue
    a,b=(L if k[L[0]] else L[::-1]);A=Z['T'][a].astype('f8');B=Z['T'][b].astype('f8');u=lm[_r[a]].reshape(3,2);D=np.linalg.norm(B[:,None]-A[None],axis=2);j=D.argmin(1);m=D.min(1)<1e-4
    if m.sum()!=2:continue
    f=[q for q in range(3) if q not in j[m]][0];j=np.where(m,j,f);_add.append((b,u[j]))
if _add:
    ix=np.r_[_k,[b for b,_ in _add]];_L=np.concatenate([lm.reshape(len(_k),3,2),np.array([u for _,u in _add],lm.dtype)]);od=np.argsort(ix,kind='stable');lm=_L[od].reshape((len(ix),)+lm.shape[1:]);k=k.copy();k[ix]=True
print('prints completed',len(_add));T=Z['T'][k].astype('f8');N=Z['N'][k];U=Z['U'][k];t=Z['t'][k];q=Z['q'][k];x=Z['x'][k];g=Z['g'][k]
# sheets closer than 1.6 mm to what is under them flicker on a phone: lift them
nt=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);ar=np.linalg.norm(nt,axis=1);nt/=np.maximum(ar,1e-12)[:,None];st=np.nonzero(g<3)[0];bv=BVHTree.FromPolygons(T[st].reshape(-1,3).tolist(),np.arange(len(st)*3).reshape(-1,3).tolist());lift=np.zeros(len(T));und={}
for ii,i in enumerate(st):
    if ar[i]<4e-6:continue
    for w in((1/3,1/3,1/3),(.7,.15,.15),(.15,.7,.15),(.15,.15,.7)):
        p=w[0]*T[i,0]+w[1]*T[i,1]+w[2]*T[i,2];h=bv.ray_cast(Vector(p+nt[i]*2e-6),Vector(nt[i]),.0015)
        if h[0] is None or h[2]==ii:continue
        j=st[h[2]]
        if nt[j]@nt[i]>.97 and ar[j]>4e-6:lift[j]=max(lift[j],.0018-h[3]);und.setdefault(i,set()).add(j)
# the same from the sheet's side (a small print on a large panel), a whole sheet moves together
GAP=.0032 if SCL>=30 else .0020
for ii,i in enumerate(st):
    if ar[i]<4e-6 or lift[i]>0:continue
    for w in((1/3,1/3,1/3),(.7,.15,.15),(.15,.7,.15),(.15,.15,.7)):
        p=w[0]*T[i,0]+w[1]*T[i,1]+w[2]*T[i,2];h=bv.ray_cast(Vector(p-nt[i]*2e-6),Vector(-nt[i]),GAP)
        if h[0] is not None and h[2]!=ii and nt[st[h[2]]]@nt[i]>.97:lift[i]=max(lift[i],GAP-h[3]);und.setdefault(st[h[2]],set()).add(i)
_ob=Z['o'][k]
# the rim of a face that a print nearly covers was baked in the print's shadow: it takes the light of the print
lm=lm.copy();_n=0
for j,I in und.items():
    I=[i for i in I if x[i]==10 and x[j]!=10]
    if I and ar[I].sum()>.35*ar[j]:
        f=np.nonzero((_ob==_ob[j])&(nt@nt[j]>.99))[0];lm[f]=lm[I].reshape(-1,2).mean(0);_n+=len(f)
print('rims',_n)
for o_ in np.unique(_ob[lift>0]):
    f=np.nonzero(_ob==o_)[0]
    for i in f[lift[f]>0]:e=f[(nt[f]@nt[i]>.999)&(np.abs((T[f].mean(1)-T[i].mean(0))@nt[i])<2e-4)];lift[e]=lift[e].max()
T=(T+nt[:,None]*lift[:,None,None]);print('lifted',(lift>0).sum(),round(time.time()-t0,1))
if SH=='salon':   # butt the floor boards: a 2 mm gap turns into dotted lines on a phone
    f=np.nonzero((x==2)&(np.ptp(T[...,1],axis=1)<1e-4)&(np.abs(T[...,1].mean(1))<.0035)&(N[:,0,1]>.9))[0];v=T[f][...,0];s=np.round((v+4.6)/.196)*.196-4.6;T[f,:,0]=np.where(np.abs(v-s)<.0015,s,v);print('boards',len(f))
if SH=='ramen':   # the boards of the counter meet (what is behind them was culled, a gap would look into the kitchen)
    import ramen as _r;f=np.nonzero(((T[...,2]>-.8635)&(T[...,2]<-.8485)&(T[...,1]>.095)&(T[...,1]<.985)).all(1)&(np.ptp(T[...,0],axis=1)<.26))[0];m=np.mod(T[f][...,0]-_r.X0+1e-4,.25);T[f,:,0]-=np.where((m>.009)&(m<.0155),.010,0);print('counter',len(f))
# produce is too small for the light map: one texel per piece, shaded by its shape
tc=np.repeat(t[:,None],3,1);pr=np.nonzero(q[:,2]==7)[0];o=Z['o'][k];lm=lm.copy();rn=np.random.RandomState(4)
# ... taken where the piece is lit; a piece whose own texel sits in the dark borrows the one of a lit neighbour
if len(pr):
    z_=np.load(WD+'bk_lamp.npz');_a=z_['a'].astype('f4').mean(2);_m=z_['m'];_h,_w=_a.shape
    def lum(uv):
        i=np.clip((uv[:,1]*_h).astype(int),1,_h-2);j=np.clip((uv[:,0]*_w).astype(int),1,_w-2);S_=0;C_=0
        for d in(-1,0,1):
            for e in(-1,0,1):w_=_m[i+d,j+e]*1.;S_=S_+_a[i+d,j+e]*w_;C_=C_+w_
        return S_/np.maximum(C_,1)
    ob_=np.unique(o[pr]);best=np.zeros((len(ob_),2));L_=np.zeros(len(ob_));C3=np.zeros((len(ob_),3));_od=pr[np.argsort(o[pr],kind='stable')];_sp=np.split(_od,np.nonzero(np.diff(o[_od]))[0]+1);_uv=lm[pr].mean(1);_lu=np.zeros(len(o));_lu[pr]=lum(_uv)
    for n_,f in enumerate(_sp):u_=f[nt[f,1]>.15];u_=u_ if len(u_) else f;b=u_[np.argsort(_lu[u_])[int(len(u_)*.75)]];best[n_]=lm[b].mean(0);L_[n_]=_lu[b];C3[n_]=T[f].reshape(-1,3).mean(0)
    from mathutils.kdtree import KDTree
    kd=KDTree(len(C3));[kd.insert(c_,n_) for n_,c_ in enumerate(C3)];kd.balance();new=best.copy();cnt=0
    for n_ in range(len(C3)):
        q_=[i_ for _,i_,_ in kd.find_n(C3[n_],14)];md=np.percentile(L_[q_],65)
        if L_[n_]<.8*md:new[n_]=best[q_[int(np.argmin(np.abs(L_[q_]-md)))]];cnt+=1
    BEST=dict(zip(ob_,new));print('produce',len(ob_),'relit',cnt,'lum',np.percentile(L_,[5,50,95]).round(3))
for ob in np.unique(o[pr]):
    f=pr[o[pr]==ob];w=np.linalg.norm(np.cross(T[f,1]-T[f,0],T[f,2]-T[f,0]),axis=1);b=f[np.argmax(w*np.clip(nt[f,1],.05,1))];lm[f]=BEST[ob];y=T[f][...,1];h=(y-y.min())/max(np.ptp(y),1e-4)
    sh=(.26+.74*np.clip(.5+.5*N[f][...,1],0,1)**1.4)*(.55+.45*h);j=rn.uniform(.82,1.14)*(1+rn.uniform(-.06,.06,3));tc[f]=t[f][:,None]*j*sh[...,None]
# goods smaller than a texel of the light map: a face that landed on a texel buried between its neighbours is black;
# it borrows the light of a face near it that looks the same way
from scipy.spatial import cKDTree
_z=np.load(WD+'bk_lamp.npz');_a=_z['a'].astype('f4').mean(2);_h,_w=_a.shape;_u=lm.mean(1);_L=_a[np.clip((_u[:,1]*_h).astype(int),0,_h-1),np.clip((_u[:,0]*_w).astype(int),0,_w-1)]
_bb=np.full((o.max()+1,3),9e9);_bt=-_bb;np.minimum.at(_bb,o,T.min(1));np.maximum.at(_bt,o,T.max(1));_sm=((_bt-_bb).max(1)<.45)[o]&(q[:,2]!=7)&(q[:,3]==0)&(q[:,4]==0)&(g<3)
_f=np.nonzero(_sm&(ar>1e-6)&(np.ptp(lm,axis=1).max(1)*_w<4))[0];_c=T[_f].mean(1);cn=0
if len(_f)>50:
    # position and facing together: faces that look another way are far away
    _K=cKDTree(np.c_[_c,nt[_f]*.35]);_,_j=_K.query(np.c_[_c,nt[_f]*.35],k=min(40,len(_f)),workers=2);_Q=_L[_f][_j];_md=np.percentile(_Q,70,axis=1);_bad=np.nonzero(_L[_f]<.45*_md)[0]
    _pk=_j[_bad,np.abs(_Q[_bad]-.68*_md[_bad][:,None]).argmin(1)];_new=lm[_f[_pk]].mean(1);lm[_f[_bad]]=_new[:,None];cn=len(_bad)
print('goods',len(_f),'relit',cn)
c=T.mean(1);Mt=json.load(open(WD+'meta.json'));B=Mt['bounds'];ax=0 if B[3]-B[0]>=B[5]-B[2] else 2;NC=max(3,round((B[3+ax]-B[ax])/(4.5 if SCL==15 or SH=='eda' else 12)));ch=np.clip(((c[:,ax]-B[ax])/(B[3+ax]-B[ax])*NC).astype(int),0,NC-1);CN=[str(i) for i in range(NC)];DT=np.zeros(len(CN),int)
if SH in('edt','eds'):   # a whole quarter: cells both ways, and small things apart so that they can go when far off
    assert np.abs(T).max()<SCL,np.abs(T).max();CS=22. if SH=='edt' else 27.;n0=max(1,round((B[3]-B[0])/CS));n2=max(1,round((B[5]-B[2])/CS));i0=np.clip((c[:,0]-B[0])/(B[3]-B[0])*n0,0,n0-1).astype(int);i2=np.clip((c[:,2]-B[2])/(B[5]-B[2])*n2,0,n2-1).astype(int)
    sz=np.linalg.norm(_bt-_bb,axis=1);dt=((sz<.85)[o]&(g<3)&(q[:,3]==0)).astype(int);ch=(i0*n2+i2)*2+dt;CN=['c%dx'%i for i in range(n0*n2*2)];DT=np.arange(len(CN))%2;print('cells',n0,n2,'small',dt.sum(),'of',len(dt))
mat=np.where(q[:,4]>0,99,np.where(q[:,3]>0,20+q[:,2]*2+(x==10),x)).astype(int)   # 20 lamp-flat 21 lamp-print 22 always-flat 23 always-print
blob=bytearray();out=[];nv=0
def put(a):
    while len(blob)%4:blob.append(0)
    o=len(blob);blob.extend(a.tobytes());return[o,a.size]
for ci in range(len(CN)):
    for m in np.unique(mat[ch==ci]):
        s=np.nonzero((ch==ci)&(mat==m))[0];P=T[s].reshape(-1,3);n=N[s].reshape(-1,3);r=np.repeat(q[s,0],3);me=np.repeat(q[s,1] if m<20 or m==99 else q[s,3]/10,3);ti=tc[s].reshape(-1,3)
        qp=np.round(np.clip(P/SCL,-1,1)*32767).astype('<i2');qn=np.round(np.clip(np.c_[n,r],-1,1)*127).astype('i1');ql=np.round(np.clip(lm[s].reshape(-1,2),0,1)*65535).astype('<u2');qt=np.round(np.clip(np.c_[(np.clip(ti,0,8)/8)**(1/2.2),me],0,1)*255).astype('u1');u=U[s]
        u=(u-np.floor(u.reshape(len(u),-1,2).min(1))[:,None] if m!=10 and m not in(21,23) else u).reshape(-1,2).astype('<f4')
        C=np.concatenate([a.view('u1').reshape(len(P),-1) for a in(qp,qn,ql,qt,np.round(u*4000).astype('<i4'))],1);C=np.ascontiguousarray(C);_,ix,inv=np.unique(C.view([('',C.dtype)]*C.shape[1]).ravel(),return_index=True,return_inverse=True);inv=inv.ravel();_,fi=np.unique(inv,return_index=True);rk=np.argsort(np.argsort(fi));idx=rk[inv];src=np.sort(fi)
        lo,hi=P.min(0),P.max(0);e=dict(**({'d':1} if DT[ci] else {}),c=CN[ci],m=int(m),n=len(src),tri=len(s),s=[round(float(v),3) for v in(*((lo+hi)/2),np.linalg.norm(P-(lo+hi)/2,axis=1).max())])
        e['p']=put(np.c_[qp[src],np.zeros(len(src),'<i2')]);e['q']=put(qn[src]);e['l']=put(ql[src]);e['t']=put(qt[src]);e['u']=put(u[src]);e['i']=put(idx.astype('<u4' if len(src)>65535 else '<u2'));e['w']=len(src)>65535;out.append(e);nv+=len(src)
h=json.dumps(dict(m=out,sc=SCL,b=[float(v) for v in B],p=list(Mt['probe']),o=Mt.get('out')),separators=(',',':')).encode();h+=b' '*(-len(h)%4);d=struct.pack('<I',len(h))+h+blob;gzip.GzipFile(O+SH+'.bin.gz','wb',9,mtime=0).write(d)
print('draws',len(out),'verts',nv,'bytes',len(d)//1024,'gz',os.path.getsize(O+SH+'.bin.gz')//1024,round(time.time()-t0,1))
