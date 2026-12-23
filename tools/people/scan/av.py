# av.py <Avatar> : bends a scanned avatar into the game's rest pose, maps its bones to the game's 21, keeps 7 face shapes, makes 3 detail levels
import bpy,sys,glob,os,numpy as np
from mathutils import Matrix,Vector
name=sys.argv[-1];R='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/*/'+name
bpy.ops.wm.read_factory_settings(use_empty=True)
f=glob.glob(R+'/Export/'+name+'_facial.fbx') or glob.glob(R+'/Export/'+name+'.fbx')
bpy.ops.import_scene.fbx(filepath=f[0])
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
obs=[o for o in bpy.data.objects if o.type=='MESH'];ob=max(obs,key=lambda o:len(o.data.vertices));print('meshes',[(o.name,len(o.data.vertices)) for o in obs])
me=ob.data;W=np.array(ob.matrix_world);G=np.array([[1,0,0],[0,0,1],[0,-1,0]],float) # to y up, z forward
N=len(me.vertices);co=np.empty(N*3);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
A=G@W[:3,:3];T=G@W[:3,3]
P=co@A.T+T
B={b.name.replace('Bip01 ',''):G@np.array(arm.matrix_world@b.head_local) for b in arm.data.bones}
MAP={'Pelvis':'hips','Spine':'spine','Spine1':'s1','Spine2':'chest','Neck':'neck','Head':'head'}
BN=dict(hips=0,spine=1,chest=2,neck=3,head=4,shR=5,shL=6,elR=7,elL=8,haR=9,haL=10,fiR=11,fiL=12,thR=13,thL=14,knR=15,knL=16,anR=17,anL=18,f2R=19,f2L=20)
def bone(n):
    n=n.replace('Bip01 ','')
    if n in('Bip01','Pelvis'):return[(0,1)]
    if n=='Spine':return[(1,1)]
    if n=='Spine1':return[(1,.35),(2,.65)]
    if n=='Spine2':return[(2,1)]
    if n=='Neck':return[(3,1)]
    if n[:2] in('L ','R '):
        s,k=n[0],n[2:]
        if k=='Clavicle':return[(2,1)]
        if k=='UpperArm':return[(BN['sh'+s],1)]
        if k=='Forearm':return[(BN['el'+s],1)]
        if k=='Hand' or k.startswith('Finger0'):return[(BN['ha'+s],1)]
        if k in('Finger1','Finger2','Finger3','Finger4'):return[(BN['fi'+s],1)]
        if k.startswith('Finger'):return[(BN['f2'+s],1)]
        if k=='Thigh':return[(BN['th'+s],1)]
        if k=='Calf':return[(BN['kn'+s],1)]
        if k in('Foot','Toe0','Toe0Nub'):return[(BN['an'+s],1)]
    return[(4,1)]
vg=[bone(g.name) for g in ob.vertex_groups];gn=[g.name.replace('Bip01 ','') for g in ob.vertex_groups]
WT=np.zeros((N,21));SRC=np.zeros((N,len(gn)))
for v in me.vertices:
    for g in v.groups:
        SRC[v.index,g.group]=g.weight
        for b,k in vg[g.group]:WT[v.index,b]+=g.weight*k
WT/=np.maximum(WT.sum(1,keepdims=True),1e-6)
print('joints',{k:np.round(B[k],3).tolist() for k in('Head','Neck','L UpperArm','L Forearm','L Hand','L Thigh','L Calf','L Foot')},'top',P[:,1].max(),'low',P[:,1].min(),'eye',np.round(B['LEye'],3).tolist() if 'LEye' in B else None)
# --- trunk and legs: heights matched joint by joint, the lean of the scan taken out
hipY,knY,shY=B['L Thigh'][1],B['L Calf'][1],B['L UpperArm'][1];low=P[:,1].min()
def ymap(y):return np.where(y<shY,np.interp(y,[low,knY,hipY,shY],[0,.44,.89,1.375]),y-shY+1.375)
yk=[low,B['L Foot'][1],knY,hipY,B['Spine1'][1],B['Neck'][1],B['Head'][1]];zk=[B['L Foot'][2],B['L Foot'][2],B['L Calf'][2],B['L Thigh'][2]-.012,B['Spine1'][2]-.026,B['Neck'][2]+.012,B['Head'][2]+.002]
def trunk(p):
    q=p.copy();q[:,1]=ymap(p[:,1]);q[:,2]=p[:,2]-np.interp(p[:,1],yk,zk);
    return q
def rot(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);return np.array(Vector(a).rotation_difference(Vector(b)).to_matrix())
Q=trunk(P);
armW={s:sum(WT[:,BN[k+s]] for k in('sh','el','ha','fi','f2')) for s in 'LR'}
for s,sg in(('L',1),('R',-1)):
    S0,E0,H0=B[s+' UpperArm'],B[s+' Forearm'],B[s+' Hand'];F0=np.mean([B[f'{s} Finger{i}'] for i in(1,2,3,4)],0)
    d=np.array([np.sin(.165)*sg,-np.cos(.165),0]);S1=np.array([sg*.185,1.375,0]);E1=S1+d*.29;H1=E1+d*.255;Fd=np.array([0.02*sg,-1,.06]);
    def tm(R_,a,b,ax,k):
        M=np.eye(3)+(k-1)*np.outer(ax,ax);L=R_@M;return L,b-L@a
    Ru=rot(E0-S0,d);u=(E0-S0)/np.linalg.norm(E0-S0);Mu=tm(Ru,S0,S1,u,.29/np.linalg.norm(E0-S0))
    f=(H0-E0)/np.linalg.norm(H0-E0);Rf=rot(Ru@f,d)@Ru
    hd=(F0-H0)/np.linalg.norm(F0-H0);Rh=rot(Rf@hd,Fd)@Rf
    # palm: turned to the thigh, where the game's fingers curl
    ac=B[s+' Finger1']-B[s+' Finger4'];pn=np.cross(hd,ac);pn/=np.linalg.norm(pn);tip=np.mean([B[f'{s} Finger{i}2']-B[f'{s} Finger{i}'] for i in(1,2,3,4)],0)
    if pn@tip<0:pn=-pn
    want=np.array([-.717*sg,0,-.697]);g=Rh@pn;ang=np.arctan2(np.cross(g,want)[1],g@want*1.0) if 1 else 0;gx=np.array([g[0],0,g[2]]);gx/=np.linalg.norm(gx);ang=np.arctan2(gx[2]*want[0]-gx[0]*want[2],gx@want)
    print(s,'palm twist',np.degrees(ang),'arm',np.linalg.norm(E0-S0),np.linalg.norm(H0-E0),'hand',np.linalg.norm(F0-H0),'fing',[round(float(np.linalg.norm(B[f'{s} Finger{i}1']-B[f'{s} Finger{i}'])),3) for i in(1,2,3,4)])
    RY=lambda a:np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
    Rf2=np.array(Matrix.Rotation(ang*.45,3,Vector(d)*-1))@Rf if 0 else RY(ang*.5)@Rf
    # keep the forearm on its line after the half twist
    Rf2=rot(Rf2@f,d)@Rf2;Rh=RY(ang)@Rh;Rh=rot(Rh@hd,Fd)@Rh
    Mf=tm(Rf2,E0,E1,f,.255/np.linalg.norm(H0-E0));Mh=tm(Rh,H0,H1,hd,min(1.05,max(.85,.082/np.linalg.norm(F0-H0))))
    ww=armW[s]>0
    qa=np.zeros((N,3));tot=np.zeros(N)
    for k,M in(('sh',Mu),('el',Mf),('ha',Mh),('fi',Mh),('f2',Mh)):
        w=WT[:,BN[k+s]];qa+=w[:,None]*(P@M[0].T+M[1]);tot+=w
    Q=np.where(ww[:,None],Q*(1-tot)[:,None]+qa,Q)
    if s=='L':print('finger hinge',(Mh[0]@(F0)+Mh[1]).round(3),'second',(Mh[0]@np.mean([B[f'L Finger{i}1'] for i in(1,2,3,4)],0)+Mh[1]).round(3),'H1',H1.round(3))
# --- face shapes
SH=dict(blink=[('AK_09_EyeBlinkLeft',1),('AK_10_EyeBlinkRight',1)],smile=[('AK_44_MouthSmileLeft',1.35),('AK_45_MouthSmileRight',1.35),('AK_07_CheekSquintLeft',.5),('AK_08_CheekSquintRight',.5)],open=[('AK_25_JawOpen',.75)],up=[('AK_03_BrowInnerUp',.8),('AK_04_BrowOuterUpLeft',.8),('AK_05_BrowOuterUpRight',.8)],down=[('AK_01_BrowDownLeft',1),('AK_02_BrowDownRight',1),('AK_19_EyeSquintLeft',.35),('AK_20_EyeSquintRight',.35)],sad=[('AK_30_MouthFrownLeft',.8),('AK_31_MouthFrownRight',.8),('AU_01_InnerBrowRaiser',.6)],teeth=[('AK_46_MouthStretchLeft',.7),('AK_47_MouthStretchRight',.7),('AK_48_MouthUpperUpLeft',.7),('AK_49_MouthUpperUpRight',.7),('AK_34_MouthLowerDownLeft',.6),('AK_35_MouthLowerDownRight',.6)],squint=[('AK_19_EyeSquintLeft',1),('AK_20_EyeSquintRight',1)])
KB=me.shape_keys.key_blocks if me.shape_keys else {};MO={}
for k,L in SH.items():
    d=np.zeros((N,3))
    for n,w in L:
        if n in KB:
            a=np.empty(N*3);KB[n].data.foreach_get('co',a);d+=w*(a.reshape(-1,3)-co)@A.T
        else:print('no shape',n)
    MO[k]=d;print(k,round(float(np.abs(d).max()),4),end=' ')
print()
# --- the mesh: corners split where the texture is cut
L=len(me.loops);lv=np.empty(L,int);me.loops.foreach_get('vertex_index',lv);uv=np.empty(L*2);me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
mats=[m.name for m in me.materials];print(mats,'uv',uv.min(0),uv.max(0))
kind=[0 if 'body' in m else 1 if 'head' in m else 2 for m in mats]
me.shape_keys and ob.shape_key_clear()
drop=[p.index for p in me.polygons if name=='Female_Adult_12' and kind[p.material_index]==1 and all((uv[l][0]-.363)**2+(uv[l][1]-.155)**2<.08**2 for l in p.loop_indices)];print('ring',len(drop))
for v,q in zip(me.vertices,Q):v.co=q
ob.parent=None;ob.matrix_world=Matrix();ob.modifiers.clear()
ob.vertex_groups.clear()
if drop:
    import bmesh;bm=bmesh.new();bm.from_mesh(me);bm.faces.ensure_lookup_table();bmesh.ops.delete(bm,geom=[bm.faces[i] for i in drop],context='FACES_ONLY');bm.to_mesh(me);bm.free();L=len(me.loops);lv=np.empty(L,int);me.loops.foreach_get('vertex_index',lv);uv=np.empty(L*2);me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
for b in range(21):
    g=ob.vertex_groups.new(name='b%d'%b);
    for i in np.nonzero(WT[:,b]>.003)[0]:g.add([int(i)],float(WT[i,b]),'REPLACE')
out={}
def grab(m,lv_):
    m.calc_loop_triangles();n=len(m.loop_triangles);t=np.empty(n*3,int);m.loop_triangles.foreach_get('loops',t);tm=np.empty(n,int);m.loop_triangles.foreach_get('material_index',tm)
    l=np.empty(len(m.loops),int);m.loops.foreach_get('vertex_index',l);u=np.empty(len(m.loops)*2);m.uv_layers[0].data.foreach_get('uv',u);u=u.reshape(-1,2)
    pm=np.empty(len(m.loops),int)
    for a in range(3):pm[t[a::3]]=tm
    km=np.array(kind)[pm];key=np.column_stack([l,np.round(u*8192).astype(int),km]);uq,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel()
    vv=l[ix];p=np.empty(len(m.vertices)*3);m.vertices.foreach_get('co',p);nn=np.empty(len(m.vertices)*3);m.vertices.foreach_get('normal',nn)
    w=np.zeros((len(m.vertices),21))
    for v in m.vertices:
        for g in v.groups:
            if g.group<21:w[v.index,g.group]=g.weight
    return dict(p=p.reshape(-1,3)[vv],n=nn.reshape(-1,3)[vv],uv=u[ix],k=km[ix],w=w[vv],t=inv[t].reshape(-1,3),v=vv)
D=grab(me,0)
for k in D:out['0'+k]=D[k]
for k in MO:out['m_'+k]=MO[k][D['v']]
bpy.context.view_layer.objects.active=ob;ob.select_set(True)
# the face keeps its corners longer than cloth and hair do
fg=ob.vertex_groups.new(name='face');uvv=np.zeros((N,2));uvv[lv]=uv;kv=np.full(N,-1);
for p in me.polygons:
    for i in p.vertices:kv[i]=kind[p.material_index]
fr=(kv==1)&(uvv[:,1]>.45)&(np.abs(uvv[:,0]-.5)<.17);print('face verts',fr.sum())
for i in range(N):fg.add([i],.0 if not fr[i] else 1.,'REPLACE')
for lv_,r in((1,.38),(2,.12)):
    m2=ob.copy();m2.data=me.copy();bpy.context.collection.objects.link(m2);md=m2.modifiers.new('d','DECIMATE');md.ratio=r;
    if lv_==1:md.vertex_group='face';md.invert_vertex_group=True;md.vertex_group_factor=6.
    md.use_collapse_triangulate=True
    dg=bpy.context.evaluated_depsgraph_get();e=m2.evaluated_get(dg);m3=bpy.data.meshes.new_from_object(e,preserve_all_data_layers=True,depsgraph=dg);D=grab(m3,0)
    for k in D:out[f'{lv_}'+k]=D[k]
    print('lod',lv_,len(D['p']),len(D['t']))
out['eye']=np.array([trunk(B['LEye'][None])[0],trunk(B['REye'][None])[0]]) if 'LEye' in B else np.zeros((2,3));out['nose']=trunk(B['MNose'][None])[0] if 'MNose' in B else np.zeros(3)
out['ukey']=np.array([len(D['p'])]);np.savez_compressed('x/'+name+'.npz',**out);print('OK',name,len(out['0p']),len(out['0t']),'head top',out['0p'][:,1].max())
