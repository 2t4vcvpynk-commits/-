from bs import *
Z=dict(np.load(WD+'m.npz'));VS=json.load(open(WD+'meta.json'))['views'];clear();M=mats();kinds=tuple(int(c) for c in os.environ.get('KD','0'))
mk('all',Z,np.arange(len(Z['T'])),M,kinds);lights(kinds);cyc(int(sys.argv[2]),True,int(os.environ.get('TH','4')))
S=bpy.context.scene;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EX','0'));_r=float(os.environ.get("RS","1"));S.render.resolution_x=int(844*_r);S.render.resolution_y=int(390*_r)
c=bpy.data.cameras.new('c');c.clip_start=.03;c.sensor_fit='VERTICAL';c.angle=math.radians(70);co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;fs=[]
for k in (sys.argv[1].split(',') if sys.argv[1]!='all' else VS):
    p,q=VS[k];co.location=V(*p);co.rotation_euler=(V(*q)-V(*p)).to_track_quat('-Z','Y').to_euler();f=D+f'ren/{SH}_{k}.png';S.render.filepath=f;bpy.ops.render.render(write_still=True);fs.append(f)
from PIL import Image
I=[Image.open(f).convert('RGB') for f in fs];w,h=I[0].size;W=Image.new('RGB',(w*min(2,len(I)),h*((len(I)+1)//2)));[W.paste(i,(j%2*w,j//2*h)) for j,i in enumerate(I)];W.save(D+f'ren/{SH}_sheet.png')
