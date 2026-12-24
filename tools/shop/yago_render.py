# stills of the nymphs through the microscope: python yago_render.py <kind> <frames> <spp> <size> [bg]
import bpy,sys,math,numpy as np
from mathutils import Vector
import yago
k,nf,spp,size=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);bg=sys.argv[5] if len(sys.argv)>5 else 'w';only=[int(v) for v in sys.argv[6].split(',')] if len(sys.argv)>6 else range(nf)
import os;os.makedirs('w/yago',exist_ok=True)
SR=lambda c:tuple(max(float(v),0)**2.2 for v in c)
for fr in only:
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
    def mat(nm,rough,sss,mott,coat=.0,alpha=1,bump=.25):
        m=bpy.data.materials.new(nm);m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.03,.018,.008);b.inputs['Subsurface Scale'].default_value=1;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.12;b.inputs['Alpha'].default_value=alpha
        a=N.new('ShaderNodeAttribute');a.attribute_name='tint';tc=N.new('ShaderNodeTexCoord');n1=N.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=26;n1.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],n1.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.32;r.inputs[2].default_value=.68;r.inputs[3].default_value=1-mott;r.inputs[4].default_value=1+mott*.9;L.new(n1.outputs[0],r.inputs[0])
        n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=170;n2.inputs['Detail'].default_value=4;L.new(tc.outputs['Object'],n2.inputs['Vector']);r2=N.new('ShaderNodeMapRange');r2.inputs[1].default_value=.3;r2.inputs[2].default_value=.7;r2.inputs[3].default_value=1-mott*.6;r2.inputs[4].default_value=1+mott*.4;L.new(n2.outputs[0],r2.inputs[0]);mm=N.new('ShaderNodeMath');mm.operation='MULTIPLY';L.new(r.outputs[0],mm.inputs[0]);L.new(r2.outputs[0],mm.inputs[1])
        vm=N.new('ShaderNodeVectorMath');vm.operation='SCALE';L.new(a.outputs['Color'],vm.inputs[0]);L.new(mm.outputs[0],vm.inputs['Scale']);L.new(vm.outputs[0],b.inputs['Base Color'])
        bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.004;L.new(n2.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);return m
    MT=dict(body=mat('b',.46,.35,.60,.22),eye=mat('e',.12,.0,.10,.9,1,.03),leg=mat('l',.40,.4,.25,.4),wing=mat('w',.42,.2,.22,.2),gill=mat('g',.4,.3,.35,.3,.62,.1),hair=mat('h',.6,0,.0,0,.75,0))
    TG=dict(ab='body',th='body',hd='body',mask='body',sp='body',eye='eye',ant='leg',leg='leg',wing='wing',vein='wing',gill='gill',hair='hair')
    t=fr/nf;P=yago.parts(k,1,3,t,math.sin(t*2*math.pi),dict(gin=.10,oni=-.12,aka=.05,ito=.30)[k]);par=bpy.data.objects.new('p',None);S.collection.objects.link(par)
    G={}
    for tg,V,F,c,l in P:
        g=G.setdefault(TG[tg],[[],[],[],0,{}]);
        if tg in('ab','th','hd'):   # a pale line down the back, darker flanks
            x=np.abs(V[:,0]);w=x.max()+1e-9;kx=x/w;top=(V[:,1]-V[:,1].min())/(np.ptp(V[:,1])+1e-9);s=1-.45*np.exp(-((kx-.52)/.16)**2)*(top>.45)+.55*np.exp(-(kx/.10)**2)*(top>.8);C=c[None]*s[:,None]
        else:C=np.repeat(c[None],len(V),0)
        g[0].append(V);g[1].append(F+g[3]);g[2].append(C);g[3]+=len(V)
    for nm,(V,F,C,_,_2) in G.items():
        V=np.concatenate(V);F=np.concatenate(F);C=np.concatenate(C);me=bpy.data.meshes.new(nm);me.from_pydata([(a,-c,b) for a,b,c in V],[],F.tolist());a=me.attributes.new('tint','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[np.clip(C,0,1)**2.2,np.ones(len(C))].astype('f4').ravel());me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool));me.update();o=bpy.data.objects.new(nm,me);S.collection.objects.link(o);me.materials.append(MT[nm]);o.parent=par
        if nm in('body','wing'):s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=1
    par.rotation_euler=(0,0,dict(gin=.62,oni=-.55,aka=.35,ito=-.80)[k]);par.location=(dict(gin=.02,oni=0,aka=0,ito=-.05)[k],0,0)
    # dish: white glazed bottom, some grit, a stem of water weed, the glass rim's shadow
    fm=bpy.data.materials.new('f');fm.use_nodes=True;n=fm.node_tree.nodes;L=fm.node_tree.links;b=n['Principled BSDF'];ns=n.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=2.4;ns.inputs['Detail'].default_value=9;cr=n.new('ShaderNodeValToRGB');c0,c1=(((.60,.63,.52,1),(.78,.80,.72,1)) if bg=='w' else ((.10,.11,.06,1),(.26,.27,.16,1)));cr.color_ramp.elements[0].color=c0;cr.color_ramp.elements[1].color=c1;cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.72;L.new(ns.outputs[0],cr.inputs[0]);L.new(cr.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.35
    bpy.ops.mesh.primitive_plane_add(size=12);bpy.context.object.data.materials.append(fm)
    rn=np.random.RandomState(5);gm=[]
    for i in range(5):m=bpy.data.materials.new('g%d'%i);m.use_nodes=True;q=m.node_tree.nodes['Principled BSDF'];q.inputs['Base Color'].default_value=(*SR([(.45,.36,.24),(.62,.58,.48),(.30,.27,.20),(.52,.44,.34),(.36,.42,.22)][i]),1);q.inputs['Roughness'].default_value=.5;gm.append(m)
    for i in range(150 if bg=='w' else 420):
        x,y=rn.uniform(-.95,.95,2);r=rn.uniform(.004,.016) if rn.rand()<.9 else rn.uniform(.016,.034)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r,location=(x,y,r*.45),rotation=rn.uniform(0,6,3),scale=(1,rn.uniform(.6,1),rn.uniform(.5,.9)));bpy.context.object.data.materials.append(gm[rn.randint(4)])
    for cx,cy,an,ln in((-.62,.45,-.5,.9),(.66,-.50,2.5,.8)):
        for j in range(30):
            u=j/29;px,py=cx+math.cos(an)*u*ln,cy+math.sin(an)*u*ln+.05*math.sin(u*5)
            for w in range(11):
                a2=an+(1.1 if w%2 else -1.1)+rn.uniform(-.75,.75);l=.085*(1-.4*u)*rn.uniform(.7,1.2);p0=np.array([px,py,.03+.01*math.sin(u*9)]);p1=p0+np.array([math.cos(a2)*l,math.sin(a2)*l,rn.uniform(-.01,.05)]);V,F=yago.tube([p0,(p0+p1)/2+(0,0,.012),p1],[.0032,.0028,.0008],4);me=bpy.data.meshes.new('v');me.from_pydata(V.tolist(),[],F.tolist());me.materials.append(gm[4]);o=bpy.data.objects.new('v',me);S.collection.objects.link(o)
    # ring light, a soft window from the side
    def ar(p,sz,e,c):l=bpy.data.lights.new('a','AREA');l.size=sz;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);o.location=p;o.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
    for a in np.arange(8)*math.pi/4+.2:ar((math.cos(a)*1.0,math.sin(a)*1.0,2.0),.22,5.2,(1,.97,.92))
    ar((-2.6,1.4,1.7),1.4,34,(.92,.97,1));w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.9,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.25
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;co.location=(0,-.75,3.0);tg=Vector((0,0,.05));co.rotation_euler=(tg-co.location).to_track_quat('-Z','Y').to_euler();c.angle=math.radians(dict(gin=23,oni=23,aka=25.5,ito=22)[k]);c.dof.use_dof=True;c.dof.focus_distance=(Vector((0,.08,.10))-co.location).length;c.dof.aperture_fstop=.35
    c.lens_unit='FOV';S.render.engine='CYCLES';S.cycles.samples=spp;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.render.threads_mode='FIXED';S.render.threads=int(os.environ.get('TH','4'));S.render.resolution_x=S.render.resolution_y=size;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EX','.4'));S.render.filepath=os.path.abspath(f'w/yago/{k}_{fr:02d}.png');bpy.ops.render.render(write_still=True)
