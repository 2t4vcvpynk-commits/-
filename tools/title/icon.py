# the home-screen icon: a paper lantern lit from inside. icon.py out px spp
import bpy,math,sys,os,random
from mathutils import Vector
from PIL import Image,ImageDraw,ImageFont
D=os.path.dirname(os.path.abspath(__file__))+'/';out,px,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
W,H=4096,2048;import numpy as np
yy,xx=np.mgrid[0:H:8,0:W:8].astype('f4');q=np.sqrt(((xx-W/2)/980)**2+((yy-H*.54)/980)**2);g=np.exp(-(q/.62)**2)[...,None];e=np.clip((q-.55)/.75,0,1)[...,None]
im=Image.fromarray(np.clip((np.array([226,30,16])*(1-g)+np.array([255,122,44])*g)*(1-.42*e),0,255).astype('u1')).resize((W,H),3)
f=ImageFont.truetype(D+'fonts/YujiBoku-Regular.ttf',1190)
L=Image.new('L',(W,H),0);dl=ImageDraw.Draw(L);dl.text((W//2,H//2-10),'呑',font=f,fill=255,anchor='mm',stroke_width=22,stroke_fill=255);im.paste((14,6,5),(0,0),L);im.save(D+'ttl/paper.png')
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def node(m):m.use_nodes=True;return m.node_tree,m.node_tree.nodes['Principled BSDF']
def lathe(prof,name,m,n=128):
    v=[];F=[];uv=[]
    for i,(r,z) in enumerate(prof):
        for j in range(n+1):a=j/n*2*math.pi-math.pi;v.append((math.sin(a)*r,-math.cos(a)*r,z))
    for i in range(len(prof)-1):
        for j in range(n):k=n+1;F.append((i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j))
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],F);u=me.uv_layers.new(name='UV')
    z0,z1=prof[0][1],prof[-1][1]
    for p in me.polygons:
        p.use_smooth=True
        for li in p.loop_indices:
            vi=me.loops[li].vertex_index;u.data[li].uv=((vi%(n+1))/n,(v[vi][2]-z0)/(z1-z0))
    me.materials.append(m);o=bpy.data.objects.new(name,me);S.collection.objects.link(o);return o
paper=bpy.data.materials.new('paper');t,b=node(paper);N=t.nodes;K=t.links
ti=N.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(D+'ttl/paper.png')
no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=9;no.inputs['Detail'].default_value=8;rp=N.new('ShaderNodeMapRange');rp.inputs[3].default_value=.82;rp.inputs[4].default_value=1.12;K.new(no.outputs[0],rp.inputs[0])
mu=N.new('ShaderNodeVectorMath');mu.operation='SCALE';K.new(ti.outputs[0],mu.inputs[0]);K.new(rp.outputs[0],mu.inputs['Scale'])
di=N.new('ShaderNodeBsdfDiffuse');tr=N.new('ShaderNodeBsdfTranslucent');gl=N.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.38
for x in(di,tr):K.new(mu.outputs[0],x.inputs['Color'])
m1=N.new('ShaderNodeMixShader');m1.inputs[0].default_value=.6;K.new(di.outputs[0],m1.inputs[1]);K.new(tr.outputs[0],m1.inputs[2]);m2=N.new('ShaderNodeMixShader');m2.inputs[0].default_value=.045;K.new(m1.outputs[0],m2.inputs[1]);K.new(gl.outputs[0],m2.inputs[2]);K.new(m2.outputs[0],N['Material Output'].inputs[0])
blk=bpy.data.materials.new('blk');_,b=node(blk);b.inputs['Base Color'].default_value=(.012,.010,.012,1);b.inputs['Roughness'].default_value=.28
gold=bpy.data.materials.new('gold');_,b=node(gold);b.inputs['Base Color'].default_value=(.85,.50,.16,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=.3
R=11;P=[]
for i in range(R*12+1):
    a=i/(R*12);r=.50+.52*math.sin(math.pi*a)**.62;P.append((r-.030*abs(math.cos(math.pi*a*R))**6,(a-.5)*1.86))
lathe(P,'body',paper,192)
for s in(-1,1):
    q=[(.0,.90),(.52,.90),(.555,.915),(.56,.95),(.56,1.07),(.545,1.10),(.50,1.11),(0,1.11)];lathe([(r,z*s) for r,z in q],'cap',blk);lathe([(.561,.985*s),(.572,.99*s),(.572,1.02*s),(.561,1.025*s)],'band',gold)
def li(kind,loc,e,c,size,size2=None,look=(0,0,0)):
    l=bpy.data.lights.new('l',kind);l.energy=e;l.color=c
    if kind=='AREA':l.shape='RECTANGLE';l.size=size;l.size_y=size2 or size
    else:l.shadow_soft_size=size
    o=bpy.data.objects.new('l',l);o.location=loc;o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o);return o
li('POINT',(0,-.08,-.10),float(os.environ.get('IN','330')),(1,.60,.28),.16)
li('AREA',(-3.2,-2.2,2.6),60,(1,.80,.66),.5,3);li('AREA',(3.6,-.2,.6),70,(.45,.55,1),.6,3.2);li('AREA',(-4.5,-3.0,3.6),90,(.45,.50,1),2.5,None,(0,1.9,.6))
# wall behind: deep indigo, catching the red glow
wm=bpy.data.materials.new('wall');t,b=node(wm);b.inputs['Base Color'].default_value=(.024,.030,.12,1);b.inputs['Roughness'].default_value=.75
me=bpy.data.meshes.new('w');me.from_pydata([(-9,1.9,-9),(9,1.9,-9),(9,1.9,9),(-9,1.9,9)],[],[(0,1,2,3)]);me.materials.append(wm);S.collection.objects.link(bpy.data.objects.new('w',me))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.02,.05,1)
c=bpy.data.cameras.new('c');c.lens=85;o=bpy.data.objects.new('c',c);o.location=(0,-float(os.environ.get('CD','6.2')),float(os.environ.get('CZ','-.35')));o.rotation_euler=(Vector((0,0,float(os.environ.get('TZ','0'))))-o.location).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o);S.camera=o
S.render.engine='CYCLES';S.cycles.samples=spp;S.cycles.use_denoising=True;S.render.threads_mode='FIXED';S.render.threads=2;S.view_settings.view_transform='Standard';S.view_settings.exposure=float(os.environ.get('EX','0'));S.render.resolution_x=S.render.resolution_y=px;S.render.filepath=out;bpy.ops.render.render(write_still=True)
