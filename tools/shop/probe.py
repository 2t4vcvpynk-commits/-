from bs import *
clear();Z=np.load(WD+'m.npz');k=np.load(WD+'keep.npz')['k'];M=mats();ob=mk('all',Z,np.nonzero(k&(Z['q'][:,4]==0))[0],M);S=bpy.context.scene;Mt=json.load(open(WD+'meta.json'))
c=bpy.data.cameras.new('c');c.type='PANO';c.panorama_type='EQUIRECTANGULAR';c.clip_start=.02;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;co.rotation_euler=(pi/2,0,0)
S.render.resolution_x=512;S.render.resolution_y=256;S.render.image_settings.file_format='OPEN_EXR';S.view_settings.view_transform='Raw';co.location=V(*Mt['probe'])
for n,kd in(('lamp',(0,)),('day',(1,))):
    q=Z['q'][k&(Z['q'][:,4]==0)];a=ob.data.attributes['rme'];v=np.empty(len(q)*12,'f4');a.data.foreach_get('color',v);v=v.reshape(-1,4);v[:,2]=np.repeat(q[:,3]*np.isin(q[:,2],kd),3);a.data.foreach_set('color',v.ravel());ob.data.update_tag()
    lights(kd)
    if n=='day':
        for o in S.objects:
            if o.type=='LIGHT':o.visible_camera=True
    cyc(int(sys.argv[1]),True,int(os.environ.get('TH','4')));S.render.filepath=WD+f'env_{n}.exr';bpy.ops.render.render(write_still=True)
