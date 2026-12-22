from bs import *
PRB={'din':(-.5,1.45,-5.55),'kit':(.2,1.45,1.15),'toi':(7.8,1.4,-5.8),'sta':(8.6,1.35,-8.6)}
if __name__=='__main__':
    clear();Z=np.load(D+'m.npz');k=np.load(D+'keep.npz')['k'];M=mats();ob=mk('all',Z,np.nonzero(k&(Z['g']<3))[0],M);S=bpy.context.scene
    Z=dict(Z);mv=Z['g']>=3;Z['T'][mv]+=Z['piv'][Z['g'][mv]][:,None];mk('mv',Z,np.nonzero(mv)[0],M)
    c=bpy.data.cameras.new('c');c.type='PANO';c.panorama_type='EQUIRECTANGULAR';c.clip_start=.02;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;co.rotation_euler=(pi/2,0,0)
    S.render.resolution_x=512;S.render.resolution_y=256;S.render.image_settings.file_format='OPEN_EXR';S.view_settings.view_transform='Raw'
    for n,kd in(('lamp',(0,)),('base',(1,))):
        q=Z['q'][k&(Z['g']<3)];a=ob.data.attributes['rme'];v=np.empty(len(q)*12,'f4');a.data.foreach_get('color',v);v=v.reshape(-1,4);v[:,2]=np.repeat(q[:,3]*np.isin(q[:,2],kd),3);a.data.foreach_set('color',v.ravel());ob.data.update_tag()
        lights(kd);cyc(int(sys.argv[1]),True,int(os.environ.get('TH','2')))
        for r,p in PRB.items():
            if n=='lamp' and r in('toi','sta'):continue
            co.location=V(*p);S.render.filepath=D+f'bk/env_{r}_{n}.exr';bpy.ops.render.render(write_still=True)
