import sys,json,os
from packlib import *
SH=os.environ.get('SH','konbini');WD='w/'+SH+'/';what=sys.argv[1:]
def lmap(ly):
    z=np.load(WD+f'bk_{ly}.npz');A,m=z['a'].astype('f4'),z['m'];A=core(A,m,1,2);o=np.maximum(pyoidn.denoise(np.ascontiguousarray(A),hdr=True,filter_type='RTLightmap'),0);o=core(o,m,1,1.).astype('f4');print(ly,'p50 %.4f p99 %.3f'%tuple(np.percentile(o[m].mean(1),[50,99])),flush=True);return o
if 'lm' in what:
    a=lmap('lamp');b=lmap('day')@np.array([.3,.5,.2],'f4');save(SH+'_lm',np.power(np.clip(flip(np.dstack([a,b]))/2,0,1),1/2.2),'6x6',84,1024)
if 'env' in what:
    import bpy
    def exr(p):i=bpy.data.images.load(os.path.abspath(p));i.colorspace_settings.name='Non-Color';w,h=i.size;a=np.empty(w*h*4,'f');i.pixels.foreach_get(a);return a.reshape(h,w,4)[...,:3]
    src=open('../bl/envpack.py').read();exec(src[src.index('def dirs'):src.index('def sheet')])
    T=np.zeros((768,512,3),'f')
    for j,n in enumerate(('lamp','day')):
        a=np.minimum(exr(WD+f'env_{n}.exr'),20);a=a if j==0 else np.repeat((a@np.array([.3,.5,.2]))[...,None],3,2);y=j*384;T[y:y+256]=a;T[y+256:y+384,:256]=blur(a,256,128,60);T[y+256:y+320,256:384]=blur(a,128,64,8);print(n,a.mean(),a.max())
    Image.fromarray(np.uint8(np.sqrt(np.clip(T/8,0,1))*255+.5)[::-1]).save(O+SH+'_env.webp',quality=90,method=6)
if 'tile' in what:
    for n in('bric','cobb','rubb','ashl','slat','gras'):
        for s in'dn':i=Image.open(f'tx/{n}_{s}.png').convert('RGB');i=i.resize((512,512),Image.LANCZOS) if n in('flat','leat','conc') else i;save(f't_{n}_{s}',np.asarray(i)/255.,'8x8' if s=='d' else '6x6',80,512 if n=='bric' else 1024)
if 'prt_s' in what:save('prt_s',np.asarray(Image.open('tx/prt_s.png').convert('RGB'))/255.,'6x6',86,1024)
for a in 'abcdefghijmpqrt':
    if 'prt_'+a in what:save('prt_'+a,np.asarray(Image.open(f'tx/prt_{a}.png').convert('RGB'))/255.,'6x6',86,2048)
