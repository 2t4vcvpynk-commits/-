import bpy,numpy as np,os
from PIL import Image
O='/home/user/-/public/onope/iz/';B=os.path.abspath('bk')+'/'
def exr(p):
    if not os.path.exists(p):return np.zeros((256,512,3),'f')
    i=bpy.data.images.load(p);i.colorspace_settings.name='Non-Color';w,h=i.size;a=np.empty(w*h*4,'f');i.pixels.foreach_get(a);return a.reshape(h,w,4)[...,:3]
src=open('../bl/envpack.py').read();exec(src[src.index('def dirs'):src.index('def sheet')])
def sheet(k):
    T=np.zeros((768,1024,3),'f')
    for i,n in enumerate(('din','kit','toi','sta')):
        a=np.minimum(exr(B+f'env_{n}_{k}.exr'),20);x,y=i%2*512,i//2*256;T[y:y+256,x:x+512]=a;T[512:640,i*256:i*256+256]=blur(a,256,128,60);T[640:704,i*128:i*128+128]=blur(a,128,64,8);print(n,k,a.mean())
    return T
for k in('lamp','base'):Image.fromarray(np.uint8(np.sqrt(np.clip(sheet(k)/8,0,1))*255+.5)[::-1]).save(O+f'env_{k}.webp',quality=90,method=6)
