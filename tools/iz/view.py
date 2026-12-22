from bs import *
VS={'k1':((0,1.6,1.9),(0,1.35,-3)),'k2':((-.9,1.6,-1.4),(-.9,1.25,3)),'k3':((1.6,1.6,1.9),(3.3,1.0,-.2)),'k4':((-1.6,1.6,1.7),(-3.4,1.05,-1.2)),'h1':((-4.5,1.6,-4.7),(3,1.35,-5.4)),'h2':((5.7,1.6,-5.0),(-5,1.3,-6.6)),'h3':((-1.2,1.6,-5.6),(-6.8,1.15,-3.7)),'h4':((-1.2,1.6,-5.2),(3.2,.9,-9.6)),'z1':((-2.2,1.6,-5.6),(-6.6,.9,-9.8)),'c1':((-.2,1.6,-5.3),(-1.0,1.1,-3)),'e1':((-3.0,1.6,-5.3),(-7,1.1,-5.1)),'d1':((3.4,1.6,-5.2),(5.8,1.1,-3.4)),'w1':((7.3,1.6,-5.3),(8.8,.8,-6.2)),'s1':((7.4,1.6,-9.6),(9.8,1.0,-8.0)),'s2':((9.6,1.6,-7.9),(7.4,.9,-10.2)),'b1':((-.9,1.55,-9.0),(3.6,.9,-9.0))}
clear();Z=np.load(D+'m.npz');M=mats();kinds=(0,1) if len(sys.argv)<4 or sys.argv[3]=='on' else (1,)
mk('all',Z,np.arange(len(Z['T'])),M,kinds);lights(kinds);cyc(int(sys.argv[2]),True,int(os.environ.get('TH','4')))
S=bpy.context.scene;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EX','0'));S.render.resolution_x=844;S.render.resolution_y=390
c=bpy.data.cameras.new('c');c.clip_start=.03;c.sensor_fit='VERTICAL';c.angle=math.radians(70);co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
os.makedirs(D+'ren',exist_ok=True)
for k in sys.argv[1].split(','):
    p,q=VS[k];co.location=V(*p);co.rotation_euler=(V(*q)-V(*p)).to_track_quat('-Z','Y').to_euler();S.render.filepath=D+f'ren/{k}.png';bpy.ops.render.render(write_still=True)
