# bake.py <A|B> <lamp|base> <spp>
from bs import *;import time
nm,ly,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]);t0=time.time();clear();Z=dict(np.load(D+'m.npz'));k=np.load(D+'keep.npz')['k'];g=Z['g'];gl=Z['q'][:,4]>0
lm=np.load(D+'lm.npy');M=mats();kd=(0,) if ly=='lamp' else (1,);sA=(g==0);full=np.zeros((len(k),3,2),'f4');full[k]=lm
for m in M:   # what is wanted is the light that arrives
    b=m.node_tree.nodes.get('Principled BSDF')
    for l in list(b.inputs['Metallic'].links):m.node_tree.links.remove(l)
    b.inputs['Metallic'].default_value=0
    for l in list(b.inputs['Normal'].links):m.node_tree.links.remove(l)
sel=k&(sA if nm=='A' else ~sA)&~gl;rest=~(sel)&(g<3)&~gl   # hidden faces still block light; moving parts do not
if nm=='B':
    mv=sel&(g>=3);sel&=g<3
ob=mk('T',Z,np.nonzero(sel)[0],M,kd,full[sel]);mk('rest',Z,np.nonzero(rest)[0],M,kd);tg=[ob]
if nm=='B':
    pv=Z['piv'][g[mv]];Z['T'][mv]+=pv[:,None];o2=mk('mv',Z,np.nonzero(mv)[0],M,kd,full[mv]);o2.visible_shadow=False;o2.visible_diffuse=False;tg.append(o2)
lights(kd);cyc(spp,False,int(os.environ.get('TH','4')));S=bpy.context.scene;R=2048
im=bpy.data.images.new('B',R,R,float_buffer=True,alpha=True);im.colorspace_settings.name='Non-Color';im.generated_color=(0,0,0,0)
for m in M:t=m.node_tree;n=t.nodes.new('ShaderNodeTexImage');n.image=im;t.nodes.active=n
b=S.render.bake;b.margin=0;b.use_clear=False;b.use_pass_direct=b.use_pass_indirect=True;b.use_pass_color=False;S.cycles.use_auto_tile=False
for o in tg:
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;o.data.uv_layers.active=o.data.uv_layers['LM'];o.data.uv_layers['UV'].active_render=True
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=0,use_clear=False)
a=np.empty(R*R*4,'f');im.pixels.foreach_get(a);a=a.reshape(R,R,4);mk_=a[...,3]>0;print('baked',nm,ly,round(time.time()-t0),'cover',mk_.mean(),'p50',np.median(a[mk_][:,:3],0),'p99',np.percentile(a[mk_][:,:3],99,0),flush=True);os.makedirs(D+'bk',exist_ok=True);np.savez(D+f'bk/{nm}_{ly}.npz',a=a[...,:3].astype('f2'),m=mk_)
