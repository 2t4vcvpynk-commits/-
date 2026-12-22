from bs import *
VS={'k1':((-6.3,1.6,-1.9),(2,1.1,-2.0)),'k2':((-1.0,1.6,-2.3),(.3,1.0,-.6)),'k3':((3.2,1.6,-1.7),(-3,1.1,-3.2)),'k4':((-3.2,1.6,-2.3),(-3.3,1.05,-.6)),'h1':((-6.1,1.6,-4.9),(3,1.2,-5.1)),'h2':((4.9,1.6,-5.2),(-5,1.2,-4.8)),'h3':((-1.2,1.6,-5.3),(-1.9,1.1,-3)),'h4':((1.8,1.6,-5.2),(3.0,1.15,-3)),'z1':((-4.6,1.6,-7.6),(-2,.9,-9.8)),'z2':((-2.3,1.3,-8.5),(-2.6,.8,-10.4)),'b1':((-1.55,1.6,-5.2),(-1.55,.85,-7.2)),'b2':((2.9,1.25,-6.2),(1.9,.85,-6.9)),'g1':((3.6,1.6,-7.4),(3.8,1.0,-9.8)),'e1':((-3.0,1.6,-5.3),(-7,1.15,-4.7)),'r1':((-5.4,1.6,-5.4),(-5.5,1.2,-3)),'c1':((6.2,1.6,-4.9),(6.3,1.3,-10)),'a2':((-5.4,1.6,-7.75),(5,1.2,-7.8)),'e2':((4.4,1.6,-7.6),(5.6,1.5,-5)),'w1':((-4.9,1.6,-6.2),(-7,1.0,-7.4))}
clear();Z=dict(np.load(D+'m.npz'));Z['T']=(Z['T']+Z['piv'][Z['g']][:,None]).astype('f4');M=mats();kinds=(0,1) if len(sys.argv)<4 or sys.argv[3]=='on' else (1,)
mk('all',Z,np.arange(len(Z['T'])),M,kinds);lights(kinds);cyc(int(sys.argv[2]),True,int(os.environ.get('TH','4')))
S=bpy.context.scene;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EX','0'));_r=float(os.environ.get("RS","1"));S.render.resolution_x=int(844*_r);S.render.resolution_y=int(390*_r)
c=bpy.data.cameras.new('c');c.clip_start=.03;c.sensor_fit='VERTICAL';c.angle=math.radians(70);co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
os.makedirs(D+'ren',exist_ok=True)
for k in sys.argv[1].split(','):
    p,q=VS[k];co.location=V(*p);co.rotation_euler=(V(*q)-V(*p)).to_track_quat('-Z','Y').to_euler();S.render.filepath=D+f'ren/{k}.png';bpy.ops.render.render(write_still=True)
