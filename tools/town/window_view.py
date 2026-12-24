# the view from the flat's window: a real rendered neighbourhood at three hours
import sys;sys.path.insert(0,__file__.rsplit('/',1)[0])
from lib import *
import numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;kind=sys.argv[1];r=random.Random(11);T='/home/user/-/public/onope/tex/'
def facade(name,base,win,lit,cw,ch,glass,bal=False):
    """tiling facade painted once per look: wall, windows with frames, some lit"""
    n=16;P=48;a=np.zeros((n*P,n*P,3),'f');e=np.zeros_like(a);a[:]=base;q=np.random.default_rng(abs(hash(name))%9999 if 0 else len(name)*7)
    a*=1+q.normal(0,.02,(n*P,n*P,1))
    for y in range(n):
        for x in range(n):
            y0,x0=y*P,x*P;h0,h1=int(P*.22),int(P*.8);w0,w1=int(P*win),int(P*(1-win));g=np.array(glass)*q.uniform(.7,1.3);a[y0+h0-2:y0+h1+2,x0+w0-2:x0+w1+2]=np.array(base)*.5;a[y0+h0:y0+h1,x0+w0:x0+w1]=g;m=(w0+w1)//2;a[y0+h0:y0+h1,x0+m-1:x0+m+1]=np.array(base)*.6
            if q.random()<.4:a[y0+h0:y0+h1,x0+w0:x0+w0+int((w1-w0)*q.uniform(.3,1))]=np.array([.75,.73,.68])*q.uniform(.7,1)
            if bal:a[y0+h1-12:y0+h1+6,x0+3:x0+P-3]=np.array(base)*.82;a[y0+h1+6:y0+h1+8,x0:x0+P]=np.array(base)*.4
            if q.random()<lit:
                c=np.array([[1,.78,.48],[1,.9,.72],[.85,.93,1]][q.integers(0,3)])*q.uniform(.4,1);e[y0+h0:y0+h1-(18 if bal else 0),x0+w0:x0+w1]=c
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=.6
    uv=N.new('ShaderNodeUVMap');uv.uv_map='UVMap'
    for k,(im,sock) in enumerate(((a,'Base Color'),(e,'Emission Color'))):
        i=bpy.data.images.new(name+str(k),n*P,n*P);i.pixels.foreach_set(np.concatenate([np.clip(im[::-1],0,1),np.ones((n*P,n*P,1),'f')],-1).astype('f').ravel());i.pack();t=N.new('ShaderNodeTexImage');t.image=i;L.new(uv.outputs[0],t.inputs[0]);L.new(t.outputs[0],b.inputs[sock])
    b.inputs['Emission Strength'].default_value={'day':0,'dusk':1.1,'night':1.5}[kind];m['cell']=(cw,ch);return m
li={'day':0,'dusk':.32,'night':.42}[kind]
F=[facade('mansionA',(.62,.58,.52),.12,li,3.2,2.9,(.10,.13,.16),True),facade('officeBB',(.42,.45,.48),.06,li*.9,2.4,3.4,(.12,.17,.22)),facade('tileCCC',(.50,.38,.31),.2,li,3.0,2.9,(.09,.11,.13),True),facade('whiteDDDD',(.72,.71,.68),.16,li,3.0,2.9,(.10,.13,.15),True),facade('towerEEEEE',(.36,.42,.47),.03,li,2.2,3.3,(.16,.23,.30))]
roofM=mat('roofc',0x8c8a86,.9,var=.1);stm=mat('stm',0x6a6e72,.5,.5)
def bld(x,z,w,d,h,m,ry=0):
    o=box(w,h,d,m,0,h/2,0,0);l=o.data.uv_layers['UVMap'];cw,ch=m['cell'];ox=r.randint(0,15);oy=r.randint(0,15)
    for p in o.data.polygons:
        for a in p.loop_indices:
            c=o.data.vertices[o.data.loops[a].vertex_index].co;n=p.normal;u=(c.y if abs(n.x)>.5 else c.x);l.data[a].uv=(((u/cw)+ox)/16,((c.z)/ch+oy)/16)
        if abs(p.normal.z)>.5:
            for a in p.loop_indices:l.data[a].uv=(.001,.002)
    M=Matrix.Translation(V(x,0,z))@R(0,ry,0);o.data.transform(M)
    for q in [box(w*.98,.9,.2,roofM,0,h+.45,d*.49,0),box(w*.98,.9,.2,roofM,0,h+.45,-d*.49,0),box(.2,.9,d*.98,roofM,w*.49,h+.45,0,0),box(.2,.9,d*.98,roofM,-w*.49,h+.45,0,0),box(min(4,w*.3),3,min(4,d*.3),roofM,w*.2,h+1.5,0,.05)]+([cyl(1.1,1.1,2.2,mat('tank',0xc9cdd0,.5),-w*.25,h+2.4,0,20)] if r.random()<.5 else [])+([tube([(w*.3,h,0),(w*.3,h+6,0)],.06,stm)] if r.random()<.5 else []):q.data.transform(M)
# near: scanned-look houses, then low flats, then the bay side's high-rises
GL=D+'gl/';HS=[];TR=[]
for f in('house','house2','tree'):
    before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=GL+f+'.glb');new=[o for o in bpy.data.objects if o not in before];ms=[o for o in new if o.type=='MESH']
    bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in ms];bpy.context.view_layer.objects.active=ms[0];bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM');bpy.ops.object.make_single_user(object=True,obdata=True);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    o=join(ms);c=[v.co for v in o.data.vertices];lo=Vector([min(q[i] for q in c) for i in range(3)]);hi=Vector([max(q[i] for q in c) for i in range(3)]);print(f,[round(a,1) for a in hi-lo]);o.data.transform(Matrix.Translation(-Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))))
    if f[0]=='h':HS.append(o)
    else:TR.append(o)
    o.location=(0,0,-500)
GY=0
def house(x,z,ry,s=1):
    o=r.choice(HS);k=bpy.data.objects.new('h',o.data);k.matrix_world=Matrix.Translation(V(x,GY,z))@R(0,ry,0)@Matrix.Scale(s,4);S.collection.objects.link(k)
for row,z in enumerate((-19,-31,-44)):
    x=-46-row*8+r.uniform(0,5)
    while x<50+row*8:
        house(x,z+r.uniform(-1,1),r.choice((0,pi)),r.uniform(.95,1.1));x+=r.uniform(10.5,13)
for z,n,hh in((-62,9,(9,17)),(-90,9,(12,26)),(-135,10,(18,42)),(-210,11,(30,70)),(-330,12,(50,130))):
    sp=abs(z)*1.05
    for i in range(n):
        w=r.uniform(.6,1.0)*2*sp/n*.82;bld(-sp+(i+.5)*2*sp/n+r.uniform(-2,2),z+r.uniform(-7,7),w,r.uniform(10,16),r.uniform(*hh),F[4] if z<-200 and r.random()<.55 else r.choice(F[:4]),r.uniform(-.12,.12))
box(1400,.1,1400,mat('grd',0x4a4b4c,.9),0,-.05,-400,0)
for i in range(34):
    k=bpy.data.objects.new('t',TR[0].data);k.matrix_world=Matrix.Translation(V(r.uniform(-60,60),0,r.choice((-25.2,-37.5,-51,-54))+r.uniform(-1.2,1.2)))@R(0,r.uniform(0,6),0)@Matrix.Scale(r.uniform(.7,1.25),4);S.collection.objects.link(k)

# right under the window: our own strip of gravel, a block wall, the lane, the neighbours' fronts
def tmat(n,f,sc,tint=(1,1,1),rough=.9,nf=None):
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=rough
    g=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/sc,1/sc,1/sc);L.new(g.outputs['Position'],mp.inputs[0])
    def t(q,nc=False):
        i=N.new('ShaderNodeTexImage');i.image=bpy.data.images.load(T+q,check_existing=True);i.projection='BOX';i.projection_blend=.1;L.new(mp.outputs[0],i.inputs[0])
        if nc:i.image.colorspace_settings.name='Non-Color'
        return i
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;cs=[q for q in mx.inputs if q.type=='RGBA'];L.new(t(f).outputs[0],cs[0]);cs[1].default_value=tint+(1,)
    no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.35;no.inputs['Detail'].default_value=5;L.new(g.outputs['Position'],no.inputs['Vector']);mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=.7;mr.inputs['To Min'].default_value=.72;mr.inputs['To Max'].default_value=1.12;L.new(no.outputs[0],mr.inputs[0])
    m2=N.new('ShaderNodeMix');m2.data_type='RGBA';m2.blend_type='MULTIPLY';m2.inputs[0].default_value=1;c2=[q for q in m2.inputs if q.type=='RGBA'];L.new([q for q in mx.outputs if q.type=='RGBA'][0],c2[0]);L.new(mr.outputs[0],c2[1]);L.new([q for q in m2.outputs if q.type=='RGBA'][0],b.inputs['Base Color']);return m
asp=tmat('nasp','asphalt_d.jpg',3.2,(1,1,1.02));con=tmat('ncon','concrete_d.jpg',2.6,(1.05,1.03,1));grav=tmat('ngrv','asphalt_d.jpg',1.1,(1.5,1.42,1.28));pav=tmat('npav','sidewalk_d.jpg',2.2);blk=tmat('nblk','concrete_d.jpg',2.0,(.95,.94,.9))
box(160,.1,10.5,asp,0,-.03,-8,0);box(160,.12,3.2,grav,0,-.02,-1.5,0);box(160,.12,.42,con,0,-.01,-3.45,0);box(160,.12,.42,con,0,-.01,-11.0,0);box(160,.1,7,con,0,-.035,-14.6,0)
wh=mat('wline',0xdcdcd6,.8,var=.2);[box(160,.004,.13,wh,0,.024,z,0) for z in(-3.95,-10.5)]
for x in range(-40,41,8):box(.5,.02,.32,mat('grate',0x3c4042,.5,.7),x+1.1,.06,-3.45,0)
cyl(.33,.33,.01,mat('mh',0x4a4c4c,.6,.6),-2.6,.03,-7.2,28);cyl(.3,.3,.01,mat('mh',0x4a4c4c,.6,.6),5.4,.03,-5.7,28)
def wall(x0,x1,z,h=1.2):
    n=int(round((x1-x0)/.4));w=(x1-x0)/n;rows=int(h/.2)
    box(x1-x0,h,.1,mat('mortar',0x7d7b75,.95),(x0+x1)/2,h/2,z,0)
    for j in range(rows):
        for i in range(n):box(w-.012,.188,.125,blk,x0+(i+.5)*w,.1+j*.2,z,.004)
    box(x1-x0+.02,.05,.16,con,(x0+x1)/2,h+.025,z,.008)
wall(-24,24,-3.05)
x=-46
while x<46:
    w=r.uniform(6.5,9);g=r.uniform(2.6,3.2);wall(x,x+w,-11.3,r.choice((.8,1.0,1.2)))
    if r.random()<.8:
        for k in range(int(w/.75)):
            t=bpy.data.objects.new('hb',TR[0].data);s0=r.uniform(.24,.32);t.matrix_world=Matrix.Translation(V(x+.4+k*.75,-.35,-12.0+r.uniform(-.15,.15)))@R(0,r.uniform(0,6),0)@Matrix.Scale(s0,4);S.collection.objects.link(t)
    x+=w+g
CR=[]
for f in('ktruck','taxi','scooter'):
    before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=GL+f+'.glb');ms=[o for o in bpy.data.objects if o not in before and o.type=='MESH'];
    bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in ms];bpy.context.view_layer.objects.active=ms[0];bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM');bpy.ops.object.make_single_user(object=True,obdata=True);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    o=join(ms);c=[v.co for v in o.data.vertices];lo=Vector([min(q[i] for q in c) for i in range(3)]);hi=Vector([max(q[i] for q in c) for i in range(3)]);print(f,[round(a,2) for a in hi-lo]);d=hi-lo;L0={'ktruck':3.4,'taxi':4.3,'scooter':1.7}[f];o.data.transform(Matrix.Scale(L0/max(d.x,d.y),4)@Matrix.Translation(-Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))));o.location=(0,0,-500);CR.append((o,d.x>d.y))
def car(i,x,z,ry):
    o,ax=CR[i];k=bpy.data.objects.new('c',o.data);k.matrix_world=Matrix.Translation(V(x,.02,z))@R(0,ry+(pi/2 if ax else 0),0);S.collection.objects.link(k)
car(0,-8.5,-14.6,0);car(1,12.4,-9.2,pi/2);car(2,3.0,-12.6,.5)
r2=random.Random(5)
for sd in(-1,1):
    for z in(-19,-31):
        x=57 if z==-19 else 62
        while x<150:
            k=bpy.data.objects.new('h',r2.choice(HS).data);k.matrix_world=Matrix.Translation(V(sd*x,0,z+r2.uniform(-1,1)))@R(0,r2.choice((0,pi)),0);S.collection.objects.link(k);x+=r2.uniform(10.5,13)
    for x in(75,110,150,200,260):o=bld(sd*x,r2.uniform(-60,-85),r2.uniform(16,26),12,r2.uniform(12,34),r2.choice(F[:4]))
for i in range(9):
    cyl(.17,.13,.26,mat('pot%d'%(i%3),(0x8a4a32,0xb8b2a6,0x4a4e50)[i%3],.8),-3.6+i*.62+(.9 if i>4 else 0),.17,-2.6,20);t=bpy.data.objects.new('pp',TR[0].data);t.matrix_world=Matrix.Translation(V(-3.6+i*.62+(.9 if i>4 else 0),.0,-2.6))@R(0,i*1.3,0)@Matrix.Scale(.13+.03*(i%3),4);S.collection.objects.link(t)
# laundry poles, meters and the odd planter on our side
for x in(-7.5,7.6):cyl(.035,.035,1.9,stm,x,.95,-1.9,12)
tube([(-7.7,1.85,-1.9),(7.8,1.85,-1.9)],.016,stm,8)
# pole and wires close by
tube([(7.2,0,-11.5),(7.2,10.5,-11.5)],.14,mat('pole',0x8a8782,.9),14);[box(1.6,.09,.09,stm,7.2,y,-11.5) for y in(9.9,9.2)];cyl(.28,.28,.8,mat('tr',0x9a9d9c,.6),7.6,8.4,-11.4)
for k,(y,dx) in enumerate(((9.98,-.7),(9.98,0),(9.98,.7),(9.28,-.6),(9.28,.6),(8.0,0),(7.7,0))):
    for sx in(-1,1):tube([(7.2+dx*.0+sx*28*t,y-.9*math.sin(pi*t)*1.0+(0 if sx<0 else .1*t),-11.5+dx*.4-3*t*(sx<0)) for t in(0,.2,.4,.6,.8,1)],.012 if k<5 else .025,mat('wire',0x101112,.6),5,4)
# sky: the Poly Haven panorama already in the game
im=bpy.data.images.load(T+{'day':'sky_day.jpg','dusk':'sky_dusk.jpg','night':'sky_night.jpg'}[kind]);w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;N=w.node_tree.nodes;L=w.node_tree.links;e=N.new('ShaderNodeTexEnvironment');e.image=im;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,math.radians(float(sys.argv[2])));L.new(tc.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],e.inputs[0]);L.new(e.outputs[0],N['Background'].inputs[0]);N['Background'].inputs[1].default_value={'day':1.0,'dusk':.8,'night':.5}[kind];print('sky',tuple(im.size))
if kind!='night':
    l=bpy.data.lights.new('sun','SUN');l.energy={'day':3.6,'dusk':1.1}[kind];l.color=(1,.93,.82) if kind=='day' else (1,.55,.32);l.angle=.01;o=bpy.data.objects.new('sun',l);o.rotation_euler=(V(-.75,-.55 if kind=='day' else -.12,-.45)).normalized().to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
else:
    for i in range(16):
        l=bpy.data.lights.new('p','POINT');l.energy=260;l.color=(1,.86,.66);l.shadow_soft_size=.15;o=bpy.data.objects.new('p',l);o.location=V(-40+(i%8)*11,5.2,(-25,-38)[i//8]);S.collection.objects.link(o)
hz={'day':(.50,.62,.76),'dusk':(.62,.40,.34),'night':(.018,.022,.04)}[kind]
for m in bpy.data.materials:
    if not m.node_tree:continue
    N=m.node_tree.nodes;L=m.node_tree.links;o=[n for n in N if n.type=='OUTPUT_MATERIAL']
    if not o or not o[0].inputs[0].links:continue
    sr=o[0].inputs[0].links[0].from_socket;cd=N.new('ShaderNodeCameraData');mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=20;mr.inputs['From Max'].default_value=420;mr.inputs['To Max'].default_value=.78;L.new(cd.outputs['View Distance'],mr.inputs[0]);em=N.new('ShaderNodeEmission');em.inputs[0].default_value=hz+(1,);mx=N.new('ShaderNodeMixShader');L.new(mr.outputs[0],mx.inputs[0]);L.new(sr,mx.inputs[1]);L.new(em.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],o[0].inputs[0])
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;co.location=V(0,6.6,.0);co.rotation_euler=V(0,0,-1).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES';c.type='PANO';q=c if hasattr(c,'panorama_type') else c.cycles;q.panorama_type='EQUIRECTANGULAR';q.longitude_min=math.radians(-84);q.longitude_max=math.radians(84);q.latitude_min=math.radians(-82);q.latitude_max=math.radians(44)
S.render.engine='CYCLES';S.cycles.samples=int(sys.argv[3]);S.cycles.max_bounces=3;S.cycles.use_denoising=True;S.cycles.max_bounces=3;S.render.resolution_x=int(1792*float(sys.argv[4]));S.render.resolution_y=int(1344*float(sys.argv[4]));S.render.threads_mode='FIXED';S.render.threads=2
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure={'day':.35,'dusk':.6,'night':1.2}[kind];S.render.filepath=D+f'ren/pano_{kind}.png'
bpy.ops.render.render(write_still=True)
