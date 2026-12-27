# old bricks of the viaduct (from the town's own brick texture), made darker and sootier
import numpy as np,json
from PIL import Image
from scipy import ndimage as ni
T='/home/user/-/public/onope/tex/'
a=np.asarray(Image.open(T+'brk_d.jpg').convert('RGB').resize((1024,1024),Image.LANCZOS)).astype('f4');n=Image.open(T+'brk_n.jpg').convert('RGB').resize((1024,1024),Image.LANCZOS)
r=np.random.default_rng(3).normal(size=(1024,1024));s=ni.gaussian_filter(r,60,mode='wrap');s/=s.std();q=ni.gaussian_filter(r,5,mode='wrap');q/=q.std()
l=a.mean(2,keepdims=True);a=l+(a-l)*.72;a=a*(1-.07*np.clip(s,-2,2)[...,None])-np.clip(q-1.1,0,2)[...,None]*14;mo=np.clip(1-(a.max(2)-a.min(2))/26,0,1);mo=ni.gaussian_filter(mo,1.2)[...,None];a=np.clip(a*(1-.52*mo),0,255)
Image.fromarray(np.uint8(a)).save('tx/bric_d.png');n.save('tx/bric_n.png');G=json.load(open('tx/gain.json'));G['bric']=[float(v) for v in((a/255.)**2.2).mean((0,1))];json.dump(G,open('tx/gain.json','w'));print(G['bric'])
