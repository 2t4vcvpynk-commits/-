# bakes -> textures of the game: <name>.webp (fallback) and <name>.bin (ASTC with mips)
import gzip,numpy as np,sys,os,struct,subprocess
from PIL import Image
from scipy import ndimage as ni
import pyoidn
O='/home/user/-/public/onope/shop/';os.makedirs(O,exist_ok=True);os.makedirs('tmp',exist_ok=True)
def ld(k):
    z=np.load(f'bk/{k}.npz');return z['a'].astype('f4'),z['m']
def fill(a,m):
    i=ni.distance_transform_edt(~m,return_distances=False,return_indices=True);return a[i[0],i[1]]
def core(a,m,n,sg):   # the outermost texels of a chart were half inside the neighbouring wall: take their light from further in, smoothly
    e=ni.binary_erosion(m,iterations=n);w=ni.gaussian_filter(e.astype('f4'),sg);b=np.stack([ni.gaussian_filter(a[...,c]*e,sg) for c in range(3)],-1)/np.maximum(w,1e-6)[...,None]
    d,i=ni.distance_transform_edt(~e,return_indices=True);sm=b[i[0],i[1]];o=np.where((e|(m&(d>n*1.5+.5)))[...,None],a,sm);far=~m&(d>n*1.5+3);f=fill(np.where(m[...,None]&~e[...,None]&(d<=n*1.5+.5)[...,None],sm,a),m);o[far]=f[far];return o
def dn(a,m,g):
    n=(2 if g=='ARCH' else 1)*(2 if a.shape[0]>1024 and g=='ARCH' else 1);a=core(a,m,n,4);o=np.maximum(pyoidn.denoise(np.ascontiguousarray(a),hdr=True,filter_type='RTLightmap'),0)
    o=core(o,m,n,1.2)
    if g in('ARCH','P1'):   # the light there still remembers the fixings that came through the wall
        h=np.load('bk/hook.npz')[g];k=2048//a.shape[0];h=h.reshape(a.shape[0],k,a.shape[0],k).any((1,3)) if k>1 else h
        for _ in range(1):
            v=(m&~h).astype('f4');sg=14/k;w=ni.gaussian_filter(v,sg);b=np.stack([ni.gaussian_filter(o[...,c]*v,sg) for c in range(3)],-1)/np.maximum(w,1e-6)[...,None];o=np.where(h[...,None],b,o)
    return o.astype('f4')
def rs(a,n):   # area downscale
    im=[np.asarray(Image.fromarray(a[...,c].astype('f4')).resize((n,n),Image.BOX if a.shape[0]%n==0 else Image.LANCZOS)) for c in range(a.shape[2])];return np.stack(im,-1)
def save(name,a,blk,wq=82,fb=None,srgb=False):
    """a: float 0..1, row 0 at the top of the picture (v=1)"""
    n=a.shape[0];f=a if not fb or fb==n else rs(a,fb);Image.fromarray(np.uint8(np.clip(f,0,1)*255+.5)).save(O+name+'.webp',quality=wq,method=6)
    d=b'';lv=0;q=a;s=n
    while True:
        im=np.uint8(np.clip(q,0,1)*255+.5)[::-1];Image.fromarray(im).save(f'tmp/{os.getpid()}.png');subprocess.run(['../bl/astc/bin/astcenc-avx2','-cl',f'tmp/{os.getpid()}.png',f'tmp/{os.getpid()}.astc',blk,'-thorough','-silent'],check=True);b=open(f'tmp/{os.getpid()}.astc','rb').read()[16:];d+=struct.pack('<III',s,s,len(b))+b;lv+=1
        if s==1:break   # the chain must go down to 1x1 or the texture counts as incomplete
        s//=2;q=rs(a,s) if s>=64 else np.stack([np.asarray(Image.fromarray(q[...,c].astype('f4')).resize((s,s),Image.BOX)) for c in range(q.shape[2])],-1)
    x,y=map(int,blk.split('x'));gzip.GzipFile(O+name+'.bin.gz','wb',9,mtime=0).write(struct.pack('<III',x,y,lv)+d);print(name,n,blk,len(d)//1024,'KB gz',os.path.getsize(O+name+'.bin.gz')//1024,'webp',os.path.getsize(O+name+'.webp')//1024,flush=True)
srgb=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-9),1/2.4)-.055)
flip=lambda a:a[::-1]
