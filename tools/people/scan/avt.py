# avt.py <names..>: the three pictures of an avatar -> one, recoloured (tone.py) ; writes out/<id>.png ; with ASTC=1 also the game's files
import numpy as np,sys,glob,os
from PIL import Image
from ids import ID;import atl,tone,face
R='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/*/'
def one(name):
    g=lambda k:(glob.glob(R+name+'/Textures/*_'+k+'.tga')+[None])[0]
    b=Image.open(g('body_color')).convert('RGB');h=Image.open(g('head_color')).convert('RGB');o=g('opacity_color');o=Image.open(o).convert('RGBA') if o else Image.new('RGBA',(64,64),(0,0,0,0))
    d=dict(np.load(f'x/{name}.npz'));face.adapt(name,d);b,h,o=tone.tone(name,b,h,o,d)
    W,H=atl.W,atl.H;im=np.zeros((H,W,4),'f4');
    def put(i,a):
        x0,y0,x1,y1=atl.RECT[i];x0,x1=round(x0*W),round(x1*W);y0,y1=round(y0*H),round(y1*H);im[y0:y1,x0:x1,:a.shape[2]]=0;q=np.stack([np.asarray(Image.fromarray(a[...,c].astype('f4')).resize((x1-x0,y1-y0),Image.LANCZOS if i<2 else Image.BOX)) for c in range(a.shape[2])],-1);im[y0:y1,x0:x1,:a.shape[2]]=q
        if a.shape[2]==3:im[y0:y1,x0:x1,3]=1
    put(0,b);put(1,h);c=d['crop'];n=o.shape[0];w=o.shape[1];o=o[int((1-c[3])*n):max(int((1-c[3])*n)+4,int(np.ceil((1-c[1])*n))),int(c[0]*w):max(int(c[0]*w)+4,int(np.ceil(c[2]*w)))]
    # strands: the colour runs on under the cut-out edge
    from scipy import ndimage as ni
    a=o[...,3];m=a>.5
    if m.any():
        i=ni.distance_transform_edt(~m,return_distances=False,return_indices=True);o=np.dstack([o[...,:3][i[0],i[1]],a])
    put(2,o);im=np.clip(im,0,1);Image.fromarray(np.uint8(im*255+.5)).save(f'out/{ID[name]}.png');print(name,'ok',flush=True)
for n in sys.argv[1:]:one(n)
