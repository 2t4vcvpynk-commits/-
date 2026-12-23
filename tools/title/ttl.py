# title stills: ttl.py name spp scale  (env VWS json override)
from bs import *
import json
VS={'a':((-4.6,1.35,-4.55),(3.5,1.25,-4.9),38,2.6,2.0),   # down the aisle, lanterns
 'b':((-3.9,1.32,-4.35),(1.6,1.02,-2.1),34,2.4,2.0),      # over the counter to the kitchen
 'c':((4.6,1.45,-4.6),(-3.5,1.15,-3.6),36,3.0,2.0),
 'd':((-1.6,1.22,-3.95),(2.6,1.06,-2.3),32,2.0,1.8),
 'e':((-6.0,1.5,-5.3),(1.5,1.45,-4.6),40,3.0,2.0)}
if os.environ.get('VWS'):VS.update({k:tuple(tuple(x) if isinstance(x,list) else x for x in v) for k,v in json.loads(os.environ['VWS']).items()})
names,spp,rs=sys.argv[1].split(','),int(sys.argv[2]),float(sys.argv[3])
clear();Z=dict(np.load(D+'m.npz'));Z['T']=(Z['T']+Z['piv'][Z['g']][:,None]).astype('f4');M=mats();k_=(0,1)
mk('all',Z,np.arange(len(Z['T'])),M,k_);lights(k_);cyc(spp,True,int(os.environ.get('TH','4')))
for o in bpy.context.scene.objects:   # evening mood: the lanterns lead, the kitchen strip lights step back
    if o.type=='LIGHT':
        c=tuple(round(v,2) for v in o.data.color)
        if c==(1,.62,.32):o.data.energy*=float(os.environ.get('LA','3'));o.data.color=(1,.42,.18)
        elif c==(1,.9,.76):o.data.energy*=float(os.environ.get('KI','.4'));o.data.color=(1,.80,.56)
S=bpy.context.scene;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EX','0'));S.render.resolution_x=int(844*rs);S.render.resolution_y=int(390*rs)
c=bpy.data.cameras.new('c');c.clip_start=.03;c.sensor_fit='VERTICAL';co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
for k in names:
    p,q,fov,foc,fs=VS[k];c.angle=math.radians(fov);c.dof.use_dof=True;c.dof.focus_distance=foc;c.dof.aperture_fstop=fs;co.location=V(*p);co.rotation_euler=(V(*q)-V(*p)).to_track_quat('-Z','Y').to_euler();S.render.filepath=D+f'ttl/{k}.png';t=__import__('time').time();bpy.ops.render.render(write_still=True);print('SHOT',k,round(__import__('time').time()-t),flush=True)
