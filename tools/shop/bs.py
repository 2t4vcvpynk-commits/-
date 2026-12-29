import bpy,numpy as np,math,json,sys,os
from mathutils import Vector
D=os.path.dirname(os.path.abspath(__file__))+'/';pi=math.pi
TX=['flat','wood','hino','plas','ston','qtil','wtil','stel','tata','clot','prt','vinl','conc','leat','bric','cobb','rubb','ashl','slat','gras']
SH=os.environ.get('SH','konbini');ATL=dict(konbini='a',super='f',police='g',vbase='h',bpan='h',karaoke='i',lab='j',arms='m',stk='c',plk='d',apt='p',apg='p',cab='p',krm='q',krh='q',kra='q',skz='r',jjb='s',kgh='s',wcr='p',wcl='p',sta='c',stu='c',ste='c',pla='d',plu='d',ple='d',trn='d',gym='e',edt='t',eda='t',eds='t').get(SH,'b');WD=D+'w/'+SH+'/'
os.makedirs(WD,exist_ok=True)
def V(x,y,z):return Vector((x,-z,y))
def mats(glass=True):
    r=[]
    for i,n in enumerate(TX+['glass']):
        m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;b=N['Principled BSDF'];o=N['Material Output']
        if n=='glass':
            b.inputs['Alpha'].default_value=.12;b.inputs['Roughness'].default_value=.05;b.inputs['Base Color'].default_value=(.8,.85,.85,1)
            lp=N.new('ShaderNodeLightPath');tr=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader');L.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]);L.new(b.outputs[0],mx.inputs[1]);L.new(tr.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],o.inputs[0]);r.append(m);continue
        uv=N.new('ShaderNodeUVMap');uv.uv_map='UV'
        im=bpy.data.images.load(D+f'tx/{n}_d.png' if n!='prt' else D+f'tx/prt_{ATL}.png');im.colorspace_settings.name='Non-Color';ti=N.new('ShaderNodeTexImage');ti.image=im;L.new(uv.outputs[0],ti.inputs[0])
        g=N.new('ShaderNodeGamma');g.inputs[1].default_value=2.2;L.new(ti.outputs[0],g.inputs[0])
        a=N.new('ShaderNodeAttribute');a.attribute_name='tint';mu=N.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;L.new(g.outputs[0],mu.inputs[6]);L.new(a.outputs['Color'],mu.inputs[7]);L.new(mu.outputs[2],b.inputs['Base Color'])
        q=N.new('ShaderNodeAttribute');q.attribute_name='rme';s=N.new('ShaderNodeSeparateColor');L.new(q.outputs['Color'],s.inputs[0]);L.new(s.outputs[0],b.inputs['Roughness']);L.new(s.outputs[1],b.inputs['Metallic'])
        if n!='prt':
            ni=N.new('ShaderNodeTexImage');ni.image=bpy.data.images.load(D+f'tx/{n}_n.png');ni.image.colorspace_settings.name='Non-Color';L.new(uv.outputs[0],ni.inputs[0]);nm=N.new('ShaderNodeNormalMap');nm.uv_map='UV';nm.inputs[0].default_value=.8;L.new(ni.outputs[0],nm.inputs[1]);m['nm']=1;L.new(nm.outputs[0],b.inputs['Normal'])
        if n in('flat','prt'):
            # glowing things: seen by the eye and in reflections, let the lamps placed inside them shine through
            L.new(mu.outputs[2],b.inputs['Emission Color']);lp=N.new('ShaderNodeLightPath');ad=N.new('ShaderNodeMath');ad.operation='ADD';ad.use_clamp=True;L.new(lp.outputs['Is Camera Ray'],ad.inputs[0]);L.new(lp.outputs['Is Glossy Ray'],ad.inputs[1]);mm=N.new('ShaderNodeMath');mm.operation='MULTIPLY';L.new(ad.outputs[0],mm.inputs[0]);L.new(s.outputs[2],mm.inputs[1]);L.new(mm.outputs[0],b.inputs['Emission Strength'])
            gt=N.new('ShaderNodeMath');gt.operation='GREATER_THAN';gt.inputs[1].default_value=.01;ea=N.new('ShaderNodeAttribute');ea.attribute_name='em';L.new(ea.outputs['Fac'],gt.inputs[0]);an=N.new('ShaderNodeMath');an.operation='MULTIPLY';L.new(gt.outputs[0],an.inputs[0]);L.new(lp.outputs['Is Shadow Ray'],an.inputs[1])
            tr=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader');L.new(an.outputs[0],mx.inputs[0]);L.new(b.outputs[0],mx.inputs[1]);L.new(tr.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],o.inputs[0])
        r.append(m)
    return r
def mk(name,Z,k,M,kinds=(0,1),lm=None):
    """k = triangle selection"""
    T=Z['T'][k];n=len(T);P=np.stack([T[...,0],-T[...,2],T[...,1]],-1).reshape(-1,3);N=Z['N'][k];N=np.stack([N[...,0],-N[...,2],N[...,1]],-1).reshape(-1,3)
    me=bpy.data.meshes.new(name);me.vertices.add(n*3);me.vertices.foreach_set('co',P.ravel());me.loops.add(n*3);me.loops.foreach_set('vertex_index',np.arange(n*3,dtype='i4'));me.polygons.add(n);me.polygons.foreach_set('loop_start',np.arange(n,dtype='i4')*3)
    for m in M:me.materials.append(m)
    q=Z['q'][k];me.polygons.foreach_set('material_index',np.where(q[:,4]>0,len(TX),Z['x'][k]).astype('i4'));me.polygons.foreach_set('use_smooth',np.ones(n,bool));me.update()
    u=me.uv_layers.new(name='UV');u.data.foreach_set('uv',Z['U'][k].astype('f4').ravel())
    if lm is not None:u=me.uv_layers.new(name='LM');u.data.foreach_set('uv',lm.astype('f4').ravel())
    def ca(nm,c):a=me.attributes.new(nm,'FLOAT_COLOR','CORNER');a.data.foreach_set('color',np.repeat(np.c_[c,np.ones(n)].astype('f4'),3,0).ravel())
    ca('tint',Z['t'][k]);ca('rme',np.c_[q[:,0],q[:,1],q[:,3]*np.isin(q[:,2],kinds)]);a=me.attributes.new('em','FLOAT','CORNER');a.data.foreach_set('value',np.repeat(q[:,3].astype('f4'),3))
    me.normals_split_custom_set(N.tolist());ob=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(ob);return ob
def lights(kinds):
    S=bpy.context.scene;w=S.world or bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
    for o in[o for o in S.objects if o.type=='LIGHT']:bpy.data.objects.remove(o)
    def ar(p,w_,h,e,c,d=(0,-1,0),spread=pi):
        l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=w_;l.size_y=h;l.energy=e;l.color=c;l.spread=spread;o=bpy.data.objects.new('a',l);o.location=V(*p);dv=V(*d);o.rotation_euler=dv.to_track_quat('-Z','Y').to_euler() if abs(d[1])<.9 else (0 if d[1]<0 else pi,0,0);o.visible_camera=False;o.visible_glossy=False;S.collection.objects.link(o)
    def pt(p,r,e,c):l=bpy.data.lights.new('p','POINT');l.shadow_soft_size=r;l.energy=e;l.color=c;o=bpy.data.objects.new('p',l);o.location=V(*p);o.visible_camera=False;o.visible_glossy=False;S.collection.objects.link(o)
    L=json.load(open(WD+'lights.json'))
    for l in L:
        if l['k'] not in kinds:continue
        if l['t']=='a':ar(l['p'],l['w'],l['h'],l['e'],l['c'],l['d'],l['s'])
        else:pt(l['p'],l['r'],l['e'],l['c'])
def cyc(spp,den=True,th=4):
    S=bpy.context.scene;S.render.engine='CYCLES';c=S.cycles;c.samples=spp;c.use_denoising=den;c.max_bounces=8;c.diffuse_bounces=6;c.glossy_bounces=3;c.transparent_max_bounces=12;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;c.use_adaptive_sampling=False;S.render.threads_mode='FIXED';S.render.threads=th;S.render.use_persistent_data=True
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
