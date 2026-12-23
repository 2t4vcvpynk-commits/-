# the face on the wall of the round room: one of the game's own (invented) figures, lit from the side, drawn as scan lines of blue light
import bpy,sys,math,numpy as np,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from folk import *
from PIL import Image,ImageFilter
bpy.ops.wm.read_factory_settings(use_empty=True)
def bust(i,out):
    v,t,u,tex=figure(i,'stand');V=np.c_[v[:,0],-v[:,2],v[:,1]];me=bpy.data.meshes.new('p');me.from_pydata(V.tolist(),[],t.tolist());uv=me.uv_layers.new();uv.data.foreach_set('uv',u[t.ravel()].ravel().astype('f'));me.polygons.foreach_set('use_smooth',[True]*len(t))
    o=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(o);m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];im=n.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(tex);n.links.new(im.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55;me.materials.append(m)
    top=V[:,2].max();S=bpy.context.scene;c=bpy.data.cameras.new('c');c.lens=85;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;co.location=(0,-1.6,top-.20);co.rotation_euler=(pi/2,0,0)
    for p,e,s in(((-1.1,-1.1,top+.4),38,.5),((1.2,.5,top+.2),50,.4),((.8,-1.6,top-.1),7,1)):
        l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=s;lo=bpy.data.objects.new('l',l);S.collection.objects.link(lo);lo.location=p;import mathutils;lo.rotation_euler=(mathutils.Vector((0,0,top-.15))-mathutils.Vector(p)).to_track_quat('-Z','Y').to_euler()
    S.render.engine='CYCLES';S.cycles.samples=32;S.cycles.use_denoising=True;S.render.threads_mode='FIXED';S.render.threads=2;S.render.film_transparent=True;S.render.resolution_x=448;S.render.resolution_y=560;S.render.filepath=out;bpy.ops.render.render(write_still=True)
    [bpy.data.objects.remove(q) for q in list(bpy.data.objects)]
pi=math.pi
if __name__=='__main__':
    for i in sys.argv[1:]:bust(i,os.path.join(os.path.dirname(os.path.abspath(__file__)),f'bust_{i}.png'))
    a=np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f'bust_{sys.argv[1]}.png')),float)/255;a=a[:480,32:416];H,W=a.shape[:2]
    l=(a[...,:3]@[.3,.59,.11])*a[...,3];l=np.clip(l*1.25,0,1)**.85;yy,xx=np.mgrid[0:H,0:W];sc=.55+.45*(np.sin(yy*2*pi/4)>0);R=np.random.default_rng(4)
    for y in R.choice(H-8,9,False):h=R.integers(1,4);l[y:y+h]=np.roll(l[y:y+h],R.integers(-9,9),1)   # a few torn lines
    fade=np.clip((H-yy)/130,0,1)*np.clip(xx/30,0,1)*np.clip((W-xx)/30,0,1);g=l*sc*fade;glow=np.asarray(Image.fromarray((l*255).astype('u1')).filter(ImageFilter.GaussianBlur(9)),float)/255*fade*.22
    c=np.stack([g*.62+g**2*.4+glow*.3,g*.84+g**2*.2+glow*.6,g*1.08+glow*1.1],-1);Image.fromarray((np.clip(c,0,1)*255).astype('u1')).save('/home/user/-/public/onope/town/hayato.webp',quality=82,method=6)
    Image.fromarray((np.clip(c,0,1)*255).astype('u1')).save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../work/tn/b.png'))
