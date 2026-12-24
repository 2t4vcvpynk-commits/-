import numpy as np,glob
from PIL import Image,ImageDraw
from scipy import ndimage as ni
from cfg import c as cfg,C,MS,FS
R='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/*/'
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x)-a)/(b-a),0,1))
N=1024;LUM=np.array([.3,.59,.11],'f4')
_h={}
def pic(n,k):
    if (n,k) not in _h:_h[n,k]=np.asarray(Image.open(glob.glob(R+n+f'/Textures/*_{k}.tga')[0]).convert('RGB').resize((N,N),Image.LANCZOS),'f4')/255
    return _h[n,k]
def donor(n):   # a face to lean to: without the hair that falls over it
    a=pic(n,'head_color')
    if n=='Female_Adult_03':a=np.where((xx<N//2)[...,None],a[:,::-1],a)
    return a
yy,xx=np.mgrid[0:N,0:N];U=(xx+.5)/N;V=1-(yy+.5)/N
INN=((U<.19)&(V<.385))|((U<.375)&(V<.17))
LOW=1-sm(.700,.722,V)
FM=1-sm(.66,1.0,np.hypot((U-.5)/.165,(V-.665)/.155))
CH=np.hypot((np.abs(U-.5)-.085)/.03,(V-.655)/.03)<1   # cheeks
def ref(a):return np.median(a[CH],0)
def tris(d,sel,val,ch=1,fill=0):
    im=Image.new('F',(N,N),fill);dr=ImageDraw.Draw(im);uv=d['0uv'];
    for t in d['0t'][sel]:
        p=[(float(uv[i,0]*N),float((1-uv[i,1])*N)) for i in t];dr.polygon(p,fill=float(val),outline=float(val))
    return np.asarray(im)
def islands(d,sel):
    # connected pieces of the picture layout
    uv=np.round(d['0uv']*4096).astype(int);T=d['0t'][sel];_,inv=np.unique(uv,axis=0,return_inverse=True);inv=inv.ravel();n=inv.max()+1;from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    a=inv[T];g=coo_matrix((np.ones(len(a)*2),(np.r_[a[:,0],a[:,1]],np.r_[a[:,1],a[:,2]])),(n,n));_,l=cc(g,directed=False);return l[a[:,0]]
def tone(name,b,h,o,d):
    f=lambda i,n=N:np.asarray(i.resize((n,n),Image.LANCZOS),'f4')/255;b,h=f(b),f(h);o=np.asarray(o,'f4')/255
    B=np.dstack([b,np.ones((N,N))]);H=np.dstack([h,np.ones((N,N))])
    if name not in C:return B,H,o
    g=cfg(name);fem=name.split('_')[1]=='Female';tgt=np.array(g['sk'] or (FS if fem else MS),'f4')/255
    # --- skin of the face: own picture leaning to the others, all brought to one skin colour
    import zlib;j=np.random.RandomState(zlib.crc32(name.encode())%9999).uniform(-1,1,2);tgt=tgt*(1+.045*j[0])*np.array([1,1+.012*j[1],1+.03*j[1]],'f4');
    r0=ref(h);lum=h@LUM;ls=r0@LUM;m=0
    mix=np.zeros_like(h);mw=np.zeros((N,N),'f4')
    for n,w in g['a'].items():
        a=donor(n);k=w*(LOW if n=='Female_Adult_12' else 1-sm(.755,.785,V) if n=='Female_Adult_03' else np.ones((N,N)));mix+=k[...,None]*a*(r0/ref(a));mw+=k
    mix/=np.maximum(mw,1e-4)[...,None];k=(FM*mw)[...,None]*g['g'][1];h1=h*(1-k)+mix*k
    lum=h1@LUM
    # hair: darker than the skin and not the middle of the face (brows count, lips and lids do not)
    mid=np.hypot((U-.5)/.115,(V-.625)/.085)<1;rat=ni.gaussian_filter(lum,1.0)/ls;hm=1-sm(.42,.66,rat);hm=np.where((V>.77)&(g['hi']>0),1-sm(.56,.86,rat),hm);hm=hm*(~mid)*(V>.36)
    eye=(np.hypot((np.abs(U-.5)-.062)/.045,(V-.715)/.022)<1);hm=hm*(~eye);
    par=(V<.40)&(U>.38);hm=np.where(par,1.0*(lum>.01),hm)            # loose hair pieces at the bottom of the picture
    chest=(V<.42)&(V>.12)&(np.abs(U-.5)<.32)&(rat>.40);hm=np.where(chest,0,hm);hm=np.where(INN,0,hm)
    if g['bare']:hm=np.where(V<.62,0,hm)
    hm=ni.gaussian_filter(hm.astype('f4'),.8)
    if g['gray']:hm=hm*0
    sk=h1*(tgt/r0);
    sk=np.where(INN[...,None],h1,sk)
    if g['bare']:   # neck and chest: evened out to the same skin as the body picture
        ok=(lum>.42)&(V<.62)&~INN;w_=ni.gaussian_filter(ok.astype('f4'),40);lo=np.stack([ni.gaussian_filter(h1[...,c_]*ok,40)/np.maximum(w_,.02) for c_ in range(3)],-1);h2=np.where((lum<(lo@LUM)*.93)[...,None],lo*(1+.02*np.random.RandomState(3).randn(N,N,1)),h1);h2=np.dstack([ni.gaussian_filter(h2[...,c_],.6) for c_ in range(3)]);k=(1-sm(.60,.64,V))*(~INN);lo=np.where(lo<.02,1,lo);sk=sk*(1-k[...,None])+np.clip(h2*tgt/lo*.97,0,1)*k[...,None]
    hc=np.array(g['hair'],'f4')/255;mh=np.median(lum[(hm>.8)&(V>.4)]) if (hm>.8).any() else .1
    hr=hc*np.clip(lum/max(mh,.02),.25,3.2)[...,None]**.85
    out=sk*(1-hm[...,None])+hr*hm[...,None] if not g['gray'] else sk
    if g['gray']:
        s_=1-sm(.22,.36,(h.max(2)-h.min(2))/np.maximum(h.max(2),.05));gz=(~mid)&(~INN)&(FM<.2);l_=(h@LUM)[...,None]*np.array([.98,.98,1.0]);s_=(s_*gz)[...,None];out=out*(1-s_)+l_*s_
    # eyes: dark brown for everybody
    e=pic('Female_Adult_11','head_color');em=(np.hypot((U-.264)/.05,(V-.068)/.055)<1);out=np.where(em[...,None],e*np.array([.62,.56,.52])*0+e*np.where((np.hypot((U-.264)/.018,(V-.068)/.018)<1)[...,None],.62,.94),out)
    H[...,:3]=out;H[...,3]=1-.45*hm   # hair ~.55, skin 1
    # --- strands
    if o.shape[0]>8:
        ol=o[...,:3]@LUM;al=o[...,3];mo=np.median(ol[al>.6]) if (al>.6).any() else .1
        if not g['gray']:
            o=o.copy();gl=(o[...,:3].max(2)-o[...,:3].min(2))>.0;o[...,:3]=hc*np.clip(ol/max(mo,.02),.25,3.)[...,None]**.85
    # --- body
    w=d['0w'];T=d['0t'];sel=(d['0k'][T]==0).all(1);TB=T[sel];tw=w[TB].mean(1);pc=d['0p'][TB].mean(1)
    il=islands(d,sel);lab=np.zeros(len(TB))+1
    for i in np.unique(il):
        q=il==i;ar=np.linalg.norm(np.cross(d['0p'][TB[q][:,1]]-d['0p'][TB[q][:,0]],d['0p'][TB[q][:,2]]-d['0p'][TB[q][:,0]]),axis=1);W=(tw[q]*ar[:,None]).sum(0)/ar.sum();y=(pc[q,1]*ar).sum()/ar.sum()
        foot=W[17]+W[18];hand=W[9]+W[10]+W[11]+W[12]+W[19]+W[20];leg=W[13]+W[14]+W[15]+W[16]
        small=ar.sum()/2<.03 and y<1.08 and (hand+W[7]+W[8])>.6
        lab[q]=4 if foot>.5 else 3 if hand>.5 or small else 2 if (leg>.5 or y<.9 and pc[q,1].max()<1.12) else 1
    idx=np.nonzero(sel)[0];L=np.zeros((N,N),'f4')
    for v in(1,2,3,4):
        q=np.zeros(len(T),bool);q[idx[lab==v]]=1
        if q.any():L=np.maximum(L,0);t=tris(d,q,v);L=np.where(t>0,t,L)
    q=np.zeros(len(T),bool);q[idx[(tw[:,[9,10,11,12,19,20]].sum(1)>.75)]]=1;HM=tris(d,q,1)>0
    q[:]=0;q[idx[tw[:,[17,18]].sum(1)>.8]]=1;FT=tris(d,q,1)>0
    far=L==0;ii=ni.distance_transform_edt(far,return_distances=False,return_indices=True);L=L[ii[0],ii[1]]
    lb=b@LUM;sk0=None;f0=b
    c=b[HM&(lb>.3)&(b[...,0]>b[...,2]*1.12)];rb=np.median(c,0) if len(c)>200 else None
    skin=np.zeros((N,N),'f4')
    if rb is not None:
        cr=b/np.maximum(lb,.03)[...,None];c0=rb/(rb@LUM);dist=np.abs(cr-c0).sum(2)+.35*np.abs(np.log(np.maximum(lb,.02)/(rb@LUM)));s_=1-sm(.26,.50,ni.gaussian_filter(dist,1.2))
        allow=ni.binary_dilation(HM,iterations=14).astype('f4')
        q[:]=0;aw=tw[:,[5,6,7,8]].sum(1);
        if g['arm']:q[idx[aw>.4]]=1;allow=np.maximum(allow,tris(d,q,1))
        q[:]=0;q[idx[pc[:,1]>(1.24 if g['ch'] else 9)]]=1;allow=np.maximum(allow,tris(d,q,1)*(np.abs(cr-c0).sum(2)<.2))
        if g['leg']:q[:]=0;q[idx[(pc[:,1]<g['ly'])&(pc[:,1]>.0)]]=1;allow=np.maximum(allow,tris(d,q,1))
        skin=s_*allow;tat=(ni.gaussian_filter(skin,6)>.55)&(~HM);bl=ni.gaussian_filter(b,(9,9,0));b=np.where((tat&(lb<(bl@LUM)*.96))[...,None],bl*.98,b);skin=np.where(tat,np.maximum(skin,ni.gaussian_filter(skin,3)),skin)
        q[:]=0;q[idx[(pc[:,1]>1.24)&(tw[:,5:13].sum(1)<.4)]]=1;cz=(tris(d,q,1)>0)&(skin>.6);rc=np.median(b[cz],0) if cz.sum()>400 else rb;cw=ni.gaussian_filter((tris(d,q,1)>0).astype('f4'),10)[...,None];gn=(tgt/rb)*(1-cw)+(tgt/rc)*cw
        b=b*(1-skin[...,None])+np.clip(b*gn*.97,0,1)*skin[...,None]
    if g['bare']:   # nothing on but trunks: the print of the trunks gives way to plain jersey, every other texel is skin
        b=f0.copy();tr=(yy/N>.0385)&(yy/N<.1415)&(np.abs(U-.5)>.19);skin=ni.gaussian_filter(1-tr.astype('f4'),.7);ok=(~far)&~tr
        w_=ni.gaussian_filter(ok.astype('f4'),42);lo=np.stack([ni.gaussian_filter(b[...,c_]*ok,42)/np.maximum(w_,.02) for c_ in range(3)],-1);md=np.median(b[ok],0);gn=tgt/(lo**.62*md**.38);sb=np.clip(b*gn*.97,0,1)
        t_=(yy/N-.0385)/(.1415-.0385);rib=(t_<.15);rg=np.random.RandomState(5);ns=ni.gaussian_filter(rg.randn(N,N),(9,3))*3+ni.gaussian_filter(rg.randn(N,N),(3,14))*2;cl=.56+.035*np.clip(ns,-1.5,1.5)+.02*np.sin(xx*1.9)*(~rib);cl=np.where(rib,.60+.05*np.sin(xx*1.6),cl)-.20*np.exp(-((t_-.16)/.018)**2)-.16*np.exp(-((t_-.935)/.012)**2)
        b=sb*skin[...,None]+np.repeat(cl[...,None],3,2)*(1-skin[...,None]);far=far&~tr;L=np.where(tr,2,np.where(L==2,1,L))
    lb=b@LUM
    if g['des']:b=b*skin[...,None]+(1-skin[...,None])*np.where((L==1)[...,None],np.minimum(lb,np.maximum(ni.median_filter(lb,25)*1.25,.02))[...,None]*np.array([1,1,1.04]),b)
    if g['flat']:
        md=ni.median_filter(lb[::2,::2],61).repeat(2,0).repeat(2,1);ml=np.median(b[(L==1)&(skin<.2)&~far],0);k_=((L==1)&(skin<.3))[...,None];b=np.where(k_,ml/max(ml@LUM,.02)*(np.clip(lb/np.maximum(md,.01),.90,1.10)*(.7*md+.3*(ml@LUM)))[...,None],b);lb=b@LUM
    if g['boots']:
        k_=(b[...,0]-b[...,2]>.3)&(lb>.4);k_=ni.binary_dilation(k_,iterations=3)[...,None]*(L==4)[...,None]+k_[...,None]*(L!=4)[...,None]*(skin[...,None]<.2);b=np.where(k_,(lb*.16)[...,None]*np.array([1,.97,.94]),b)
    B[...,:3]=b
    if g['bare']:   # where the two pictures meet on the chest and back they take one colour
        pr=[];k0,v0=d['0k'],d['0v'];uv=d['0uv'];by={}
        for i_ in np.nonzero(k0==0)[0]:by.setdefault(v0[i_],i_)
        for i_ in np.nonzero(k0==1)[0]:
            if v0[i_] in by:pr.append((by[v0[i_]],i_))
        pr=np.array(pr);print('twins',len(pr));px=lambda u:(np.clip(((1-u[:,1])*N).astype(int),0,N-1),np.clip((u[:,0]*N).astype(int),0,N-1))
        def low(im,ok):w_=ni.gaussian_filter(ok.astype('f4'),9);return np.stack([ni.gaussian_filter(im[...,c_]*ok,9)/np.maximum(w_,.02) for c_ in range(3)],-1)
        hp=H[...,:3];A_=low(b,~far&~tr)[px(uv[pr[:,0]])];B_=low(hp,(hp@LUM>.25)&(V<.62)&~INN)[px(uv[pr[:,1]])];q_=np.log(np.clip(A_/np.maximum(B_,.05),.6,1.6));u1=uv[pr[:,1]]
        gy,gx=np.mgrid[0:64,0:64];gu=np.stack([(gx+.5)/64,1-(gy+.5)/64],-1);w_=np.exp(-((gu[:,:,None]-u1[None,None])**2).sum(-1)/(2*.035**2))+1e-9;F_=(w_[...,None]*q_).sum(2)/w_.sum(2)[...,None];F_=np.stack([np.asarray(Image.fromarray(F_[...,c_].astype('f4')).resize((N,N),Image.BICUBIC)) for c_ in range(3)],-1)
        H[...,:3]=np.clip(hp*np.exp(F_*((1-sm(.46,.66,V))*(~INN))[...,None]),0,1)
    a=np.where(L==1,1.0,np.where(L==2,.80,.60));B[...,3]=a*(1-skin)+.60*skin
    st={'top':float(np.median(lb[(L==1)&(skin<.2)&~far])) if ((L==1)&(skin<.2)&~far).any() else .5,'pan':float(np.median(lb[(L==2)&(skin<.2)&~far])) if ((L==2)&(skin<.2)&~far).any() else .5,'hair':float((hc*1)@LUM)}
    import json;json.dump(st,open(f'x/{name}.json','w'))
    return B,H,o
