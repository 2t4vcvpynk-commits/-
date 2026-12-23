# room2/<kind>.png -> town/rooms.webp (fallback) + town/rooms.bin.gz (ASTC with mips), 4 x 6 cells in the order of TWK
from PIL import Image,ImageEnhance
import os,struct,subprocess,gzip,numpy as np
K='konbini super ramen izakaya yakiniku bar karaoke pachinko laundry sushi stairs bakery cafe books wine flower gallery select patis trattoria salon gym hospital police'.split()
H=os.path.dirname(os.path.abspath(__file__));O='/home/user/-/public/onope/town/rooms';W,Y=640,360
A=Image.new('RGB',(W*4,Y*6))
for i,k in enumerate(K):A.paste(Image.open(f'{H}/room2/{k}.png').convert('RGB').resize((W,Y),Image.LANCZOS),(i%4*W,i//4*Y))
A.resize((2048,1728),Image.LANCZOS).save(O+'.webp',quality=84,method=6)
q=np.asarray(A,'f4')/255;d=b'';n=0
while True:
    h,w=q.shape[:2];Image.fromarray(np.uint8(np.clip(q,0,1)*255+.5)[::-1]).save(H+'/tmp/r.png');subprocess.run([H+'/../bl/astc/bin/astcenc-avx2','-cl',H+'/tmp/r.png',H+'/tmp/r.astc','6x6','-medium','-silent'],check=True)
    b=open(H+'/tmp/r.astc','rb').read()[16:];d+=struct.pack('<III',w,h,len(b))+b;n+=1
    if w==1 and h==1:break
    h2,w2=max(1,h//2),max(1,w//2);q=np.asarray(Image.fromarray(np.uint8(np.clip(q,0,1)*255+.5)).resize((w2,h2),Image.BOX),'f4')/255
open(O+'.bin.gz','wb').write(gzip.compress(struct.pack('<III',6,6,n)+d,9));print(n,os.path.getsize(O+'.webp')//1024,os.path.getsize(O+'.bin.gz')//1024,'KB')
