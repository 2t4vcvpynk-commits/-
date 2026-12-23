# puts the pictures of hall.py on one sheet: as bright as the eye takes a lit room at night, cut-open boxes filled from their surroundings
import os,numpy as np
from PIL import Image
from scipy import ndimage as nd
D=os.path.dirname(os.path.abspath(__file__))+'/';SH=os.environ['SH'];WD=D+'w/'+SH+'/';A=np.zeros((1024,1024,4),'f4')
def q(n,b,holes):
    a=np.asarray(Image.open(WD+f'h_{n}.png').convert('RGBA').resize((b[2],b[3]),Image.LANCZOS)).astype('f4')/255;c,al=a[...,:3],a[...,3]
    if n=='gate':
        l,k=nd.label((c.max(2)<.03)&(al>.6));z=nd.sum(l>0,l,range(1,k+1));m=np.isin(l,[i+1 for i in range(k) if z[i]>500]);c=c.copy();c[m]=(.42,.40,.37)
    if n!='gate':
        m=al<.6
        if holes:d=c.max(2)<.045;l,k=nd.label(nd.binary_opening(d,iterations=2));z=nd.sum(d,l,range(1,k+1));m|=nd.binary_dilation(np.isin(l,[i+1 for i in range(k) if z[i]>90]),iterations=3)
        if m.any():
            w=(~m).astype('f4');o=c.copy();done=~m
            for s in(3,8,20,60):
                g=nd.gaussian_filter(w,s);f=np.stack([nd.gaussian_filter(c[...,i]*w,s) for i in range(3)],-1)/np.maximum(g,1e-6)[...,None];t=~done&(g>.02);o[t]=f[t];done|=t
            if n=='ceil':o[m]=np.median(c[~m],0)
            c=o
        al=np.ones_like(al)
    c=1-(1-np.clip(c,0,1))**float(os.environ.get('GA','1.85'));A[b[1]:b[1]+b[3],b[0]:b[0]+b[2]]=np.dstack([c,al])
q('gate',(0,0,1024,300),0);q('back',(0,300,1024,300),1);q('floor',(0,600,512,212),1);q('ceil',(512,600,512,212),1);q('left',(0,812,512,212),1);q('right',(512,812,512,212),1)
Image.fromarray(np.uint8(A*255)).save(D+f'ren/hall_{SH}.png')
import packlib;packlib.O='/home/user/-/public/onope/town/';packlib.save('hall_'+SH,A,'6x6',86)
