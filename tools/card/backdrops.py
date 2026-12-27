from PIL import Image,ImageFilter,ImageChops,ImageEnhance
import numpy as np,os
os.makedirs('pc_o',exist_ok=True);T='/home/user/-/public/onope/tex/'
def bloom(im,k,r,th):
    a=np.asarray(im).astype(np.float32)/255;l=a.max(2,keepdims=True);b=a*np.clip((l-th)/(1-th),0,1)
    B=Image.fromarray((np.clip(b,0,1)*255).astype('uint8'));o=np.zeros_like(a)
    for q,w in((r,.5),(r*3,.35),(r*8,.25)):o+=np.asarray(B.filter(ImageFilter.GaussianBlur(q))).astype(np.float32)/255*w
    return Image.fromarray((np.clip(1-(1-a)*(1-np.clip(o*k,0,1)),0,1)*255).astype('uint8'))
src=[('dusk',None,0,0),('rain','bga_0',1.1,2.2),('noren','bga_5',.8,2.4),('shop','bgc_0',.8,2.6),('day','bgb_0',.35,2.2),('eki','bgb_1',.9,2.2),('home','bge_0',.6,2.4),('kara','bgd_1',.9,2.4)]
th=[]
for n,f,k,bl in src:
    if f is None:
        s=Image.open(T+'tt_sky.webp').convert('RGBA');t=Image.open(T+'tt_town.webp').convert('RGBA').resize((1640,745),Image.LANCZOS);s=s.resize(t.size,Image.LANCZOS);s.alpha_composite(t);im=s.convert('RGB').filter(ImageFilter.GaussianBlur(1.2))
    else:
        im=Image.open('t/%s.png'%f).convert('RGB');im=bloom(im,k,5,.62).filter(ImageFilter.GaussianBlur(bl));im=ImageEnhance.Contrast(im).enhance(1.06);im=ImageEnhance.Color(im).enhance(1.10)
    im=im.resize((1400,int(1400*im.height/im.width)),Image.LANCZOS);im.save('pc_o/pc_%s.webp'%n,quality=80,method=6);print(n,im.size,os.path.getsize('pc_o/pc_%s.webp'%n)//1024)
    th.append(im.resize((160,74),Image.LANCZOS))
o=Image.new('RGB',(160*len(th),74));[o.paste(x,(160*i,0)) for i,x in enumerate(th)];o.save('pc_o/pc_th.webp',quality=78,method=6);print(os.path.getsize('pc_o/pc_th.webp')//1024)
o=Image.new('RGB',(1400,1296));[o.paste(Image.open('pc_o/pc_%s.webp'%n).resize((700,324)),((i%2)*700,i//2*324)) for i,(n,*_) in enumerate(src)];o.save('t/pcs.png')
