# what the game itself moves or shows in the laboratory: the small living nymphs, the microscope's pictures, the computers' screens
# python lab_live.py live|scope|pc     ->  public/onope/shop/yago.bin.gz, yago_<kind>.webp, lab_pc<n>.webp
import sys,gzip,json,os,numpy as np
from PIL import Image
OUT=os.environ.get('OUT','/home/user/-/public/onope/shop/');K=('gin','oni','aka','ito')
if 'live' in sys.argv:
    import yago;B=b'';J={}
    for k in K:
        P,N,C,L=[],[],[],[]
        for tg,V,F,c,l in yago.parts(k,0,3):
            V=np.asarray(V,float);F=np.asarray(F);T=V[F];n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);ln=np.linalg.norm(n,axis=1,keepdims=True);ok=ln[:,0]>1e-9;T,F,n=T[ok],F[ok],n[ok]/ln[ok];vn=np.zeros_like(V)
            for i in range(3):np.add.at(vn,F[:,i],n*ln[ok])
            vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9;a=vn[F];s=(a*n[:,None]).sum(-1)>.45;a=np.where(s[...,None],a,n[:,None]);P.append(T.reshape(-1,3));N.append(a.reshape(-1,3));m=len(T)*3;C.append(np.tile(np.r_[np.clip(c,0,1)*255,255 if tg=='eye' else 0],(m,1)));L.append(np.full(m,l+1))
        P=np.vstack(P);N=np.vstack(N);C=np.vstack(C);L=np.concatenate(L);q=np.c_[np.round(P*20000).astype(np.int32),L].astype('<i2');n8=np.c_[np.round(N*127),np.zeros(len(N))].astype('i1');r=np.c_[q.view('i1').reshape(len(q),8),n8,C.astype('u1').view('i1')]
        u,ix=np.unique(r,axis=0,return_inverse=True);u=np.ascontiguousarray(u);J[k]=[len(u),len(ix),yago.SP[k]['mm']];
        for a in(u[:,:8].tobytes(),u[:,8:12].tobytes(),u[:,12:].tobytes(),ix.reshape(-1).astype('<u2').tobytes()):B+=a+b'\0'*(-len(a)%4)
    h=json.dumps(J).encode();h+=b' '*(-len(h)%4);open(OUT+'yago.bin.gz','wb').write(gzip.compress(len(h).to_bytes(4,'little')+h+B,9,mtime=0));print(J)
if 'scope' in sys.argv:
    for k in K:
        W=Image.new('RGB',(1920,1440))
        for i in range(12):W.paste(Image.open(f'w/yago/{k}_{i:02d}.png').convert('RGB'),(i%4*480,i//4*480))
        W.save(OUT+f'yago_{k}.webp',quality=80,method=6);print(k,os.path.getsize(OUT+f'yago_{k}.webp'))
    T=Image.new('RGB',(480,120))
    for i,k in enumerate(K):T.paste(Image.open(f'w/yago/{k}_00.png').convert('RGB').resize((120,120),Image.LANCZOS),(i*120,0))
    T.save(OUT+'yago_th.webp',quality=82)
if 'pc' in sys.argv:   # drawn by lab_pc.js
    for i in range(3):Image.open(f'w/pc{i}.png').convert('RGB').save(OUT+f'lab_pc{i}.webp',quality=80,method=6);print(os.path.getsize(OUT+f'lab_pc{i}.webp'))
