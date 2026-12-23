import sys,os,json,gzip,struct,subprocess,numpy as np
from PIL import Image
from scipy import ndimage as ni
c=np.asarray(Image.open('c.png').convert('RGBA')).astype('f4')/255;e=np.asarray(Image.open('e.png').convert('RGBA')).astype('f4')/255
H=4096
def half(a):return a.reshape(a.shape[0]//2,2,a.shape[1]//2,2,-1).mean((1,3))
cov=c[...,3:];rgb=c[...,:3]*cov;er=e[...,:1]*e[...,3:]
rgb,cv,er=half(rgb),half(cov)[...,0],half(er)[...,0]
col=rgb/np.maximum(cv,1e-3)[...,None];em=np.clip(er/np.maximum(cv,1e-3),0,1)
m=cv>.04;i=ni.distance_transform_edt(~m,return_distances=False,return_indices=True);col=col[i[0],i[1]];em=em[i[0],i[1]]
# alpha: 0..0.25 = coverage edge (cut at .125), .25..1 = how much it shines by itself at night
al=np.where(cv>=.999,.25+.75*em,np.minimum(cv*.25,.25)+np.clip(cv-.5,0,.5)*2*.75*em)
A=np.concatenate([np.clip(col,0,1),al[...,None]],-1);pad=np.zeros((H-A.shape[0],2048,4),'f4');A=np.concatenate([A,pad],0);np.save('A.npy',A)
im=np.uint8(A*255+.5);O='/home/user/-/public/onope/town/'
f=np.uint8(A.reshape(2048,2,2048//2,2,4).mean((1,3))*255+.5) if False else im
Image.fromarray(f,'RGBA').save(O+'signs.webp',quality=86,method=6,alpha_quality=80,exact=True)
os.makedirs('tmp',exist_ok=True);q=A;w,h=2048,4096;d=b'';lv=0
while True:
    Image.fromarray(np.uint8(np.clip(q,0,1)*255+.5)[::-1],'RGBA').save('tmp/l.png');subprocess.run(['../bl/astc/bin/astcenc-avx2','-cl','tmp/l.png','tmp/l.astc','6x6','-medium','-silent'],check=True);b=open('tmp/l.astc','rb').read()[16:];d+=struct.pack('<III',w,h,len(b))+b;lv+=1
    if w==1 and h==1:break
    nw,nh=max(1,w//2),max(1,h//2);q=q.reshape(nh,h//nh,nw,w//nw,4).mean((1,3));w,h=nw,nh
gzip.GzipFile(O+'signs.bin.gz','wb',9,mtime=0).write(struct.pack('<III',6,6,lv)+d)
print(lv,len(d)//1024,'KB',os.path.getsize(O+'signs.bin.gz')//1024,os.path.getsize(O+'signs.webp')//1024)
v=Image.new('RGB',(2048,3826),(120,100,90));p=Image.fromarray(im[:3826,:,:3]);al8=Image.fromarray(np.uint8(np.clip((A[:3826,:,3]-.08)/.1,0,1)*255));v.paste(p,(0,0),al8);v.save('v.png')
n=np.uint8(np.clip(A[:3826,:,:3]*np.clip((A[:3826,:,3:]-.25)/.75,0,1),0,1)*255);Image.fromarray(n).save('n.png')
