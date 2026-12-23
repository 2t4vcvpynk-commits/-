# avout.py <ids..> : out/<id>.png -> the game's picture files (webp fallback, ASTC 6x6 with all sizes)
import sys,os,struct,subprocess,gzip,numpy as np,shutil
from PIL import Image
O='/home/user/-/public/onope/people/';AS='../bl/astc/bin/astcenc-avx2'
for i in sys.argv[1:]:
    im=Image.open(f'out/{i}.png');im.resize((1344,768),Image.LANCZOS).save(O+f'av_{i}.webp',quality=82,method=5,alpha_quality=80)
    a=np.asarray(im,'f4');d=b'';lv=0;w,h=im.size
    while True:
        q=Image.fromarray(np.uint8(np.clip(a[::-1],0,255)+.5));p=f'/tmp/av{os.getpid()}';q.save(p+'.png');subprocess.run([AS,'-cl',p+'.png',p+'.astc','6x6','-medium','-silent'],check=True);b=open(p+'.astc','rb').read()[16:];d+=struct.pack('<III',w,h,len(b))+b;lv+=1
        if w==1 and h==1:break
        w,h=max(1,w//2),max(1,h//2);a=np.stack([np.asarray(Image.fromarray(a[...,c]).resize((w,h),Image.BOX)) for c in range(4)],-1)
    gzip.GzipFile(O+f'av_{i}.bin.gz','wb',9,mtime=0);open(O+f'at_{i}.bin.gz','wb').write(gzip.compress(struct.pack('<III',6,6,lv)+d,9,mtime=0));os.rename(O+f'av_{i}.webp',O+f'at_{i}.webp');shutil.copy(f'out/av_{i}.bin.gz',O+f'av_{i}.bin.gz');print(i,os.path.getsize(O+f'at_{i}.bin.gz')//1024,os.path.getsize(O+f'at_{i}.webp')//1024)
