# win.py <out.webp> x y z tx ty tz hfov spp: what one sees through the front of the house (SH=shop)
import sys
from bs import *
Z=dict(np.load(WD+'m.npz'));clear();M=mats();mk('all',Z,np.arange(len(Z['T'])),M,(0,));lights((0,));cyc(int(sys.argv[9]),True,2)
S=bpy.context.scene;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.35;S.render.resolution_x,S.render.resolution_y,S.render.resolution_percentage=1024,480,100
p=[float(v) for v in sys.argv[2:9]];c=bpy.data.cameras.new('c');c.clip_start=.03;c.sensor_fit='HORIZONTAL';c.angle=math.radians(p[6]);o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;o.location=V(*p[:3]);o.rotation_euler=(V(*p[3:6])-V(*p[:3])).to_track_quat('-Z','Y').to_euler()
f=D+'ren/win_'+SH+'.png';S.render.filepath=f;bpy.ops.render.render(write_still=True)
from PIL import Image
Image.open(f).convert('RGB').save(sys.argv[1],quality=84,method=6)
