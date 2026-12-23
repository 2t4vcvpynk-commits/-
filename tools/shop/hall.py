# the ticket hall as seen from the street: flat pictures of its floor, ceiling, walls, stair end and gate row -> town/hall_<sh>
from bs import *
Z=dict(np.load(WD+'m.npz'));Mt=json.load(open(WD+'meta.json'));H=Mt['bounds'][4];clear();M=mats()
mk('all',Z,np.nonzero(Z['q'][:,4]==0)[0],M,(0,));lights((0,));cyc(int(sys.argv[1]),True,int(os.environ.get('TH','4')));S=bpy.context.scene
S.view_settings.view_transform='Standard';S.view_settings.exposure=float(os.environ.get('EX','-.55'));S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
c=bpy.data.cameras.new('c');c.type='ORTHO';c.sensor_fit='HORIZONTAL';co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co
def shot(n,p,d,up,w,h,near,far,px):
    f=V(*d).normalized();u=V(*up).normalized();r=f.cross(u);from mathutils import Matrix
    co.matrix_world=Matrix.Translation(V(*p))@Matrix((r,u,-f)).transposed().to_4x4();c.ortho_scale=w;c.clip_start=near;c.clip_end=far;S.render.resolution_x=px;S.render.resolution_y=round(px*h/w);S.render.filepath=WD+f'h_{n}.png';bpy.ops.render.render(write_still=True)
C=min(H,3.6)
shot('gate',(0,C/2,1.0),(0,0,-1),(0,1,0),12,C,.2,3.95,1024)
shot('back',(0,C/2,-2.0),(0,0,-1),(0,1,0),12,C,.92,12,1024)
shot('floor',(0,.6,0),(0,-1,0),(0,0,-1),12,12,.40,.8,512)
shot('ceil',(0,H-.9,0),(0,1,0),(0,0,-1),12,12,.1,2,512)
shot('left',(-4.4,C/2,0),(-1,0,0),(0,1,0),12,C,.05,3,512)
shot('right',(3.4,C/2,0),(1,0,0),(0,1,0),12,C,.05,5,512)
from PIL import Image
A=Image.new('RGBA',(1024,1024));q=lambda n,b:A.paste(Image.open(WD+f'h_{n}.png').convert('RGBA').resize((b[2],b[3]),Image.LANCZOS),(b[0],b[1]))
q('gate',(0,0,1024,300));q('back',(0,300,1024,300));q('floor',(0,600,512,212));q('ceil',(512,600,512,212));q('left',(0,812,512,212));q('right',(512,812,512,212))
a=np.asarray(A).astype('f4')/255;a=a.copy();a[300:,:,3]=1;A=Image.fromarray(np.uint8(a*255));A.save(D+f'ren/hall_{SH}.png')
import packlib;packlib.O='/home/user/-/public/onope/town/';packlib.save('hall_'+SH,a,'6x6',86)
