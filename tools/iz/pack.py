from packlib import *
import json
os.makedirs('tmp',exist_ok=True);what=sys.argv[1:]
if 'lm' in what:
    import multiprocessing as mp
    def j(a):
        n,l=a;A,m=ld(f'{n}_{l}');A=core(A,m,1,2);o=np.maximum(pyoidn.denoise(np.ascontiguousarray(A),hdr=True,filter_type='RTLightmap'),0);o=core(o,m,1,1.0).astype('f4');print(n,l,'p50 %.4f p99 %.3f'%tuple(np.percentile(o[m].mean(1),[50,99])),flush=True)
        save(f'{n}_{l}',np.power(np.clip(flip(o)/2,0,1),1/2.2),'6x6' if l=='lamp' else '8x8',84,1024)
    with mp.get_context('fork').Pool(2) as p:p.map(j,[(n,l) for l in('lamp','base') for n in'AB'],1)
if 'tile' in what:
    for n in('wood','hino','plas','ston','qtil','wtil','stel','tata','clot','flat'):
        for s in'dn':
            i=Image.open(f'tx/{n}_{s}.png').convert('RGB');i=i.resize((512,512),Image.LANCZOS) if n in('flat','clot','stel') else i;a=np.asarray(i)/255.;save(f't_{n}_{s}',a,'8x8' if s=='d' else '6x6',80,512)
if 'prt' in what:save('prt',np.asarray(Image.open('tx/prt.png').convert('RGB'))/255.,'6x6',84,1024)
