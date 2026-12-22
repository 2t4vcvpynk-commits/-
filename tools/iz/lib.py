import bpy,bmesh,math,os,random
from mathutils import Vector,Matrix,Euler,noise
D=os.path.dirname(os.path.abspath(__file__))+'/'
pi=math.pi
def V(x,y,z):return Vector((x,-z,y))
def R(rx=0,ry=0,rz=0):return (Matrix.Rotation(ry,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(-rz,4,'Y'))
MATS={}
def img(f,nc=False):
    i=bpy.data.images.get(f) or bpy.data.images.load(D+'tx/'+f)
    i.name=f
    if nc:i.colorspace_settings.name='Non-Color'
    return i
def lin(c):
    if isinstance(c,int):c=((c>>16)/255,(c>>8&255)/255,(c&255)/255)
    return tuple((v/12.92 if v<.04045 else((v+.055)/1.055)**2.4) for v in c)+(1,)
def mat(n,col=None,rough=.5,metal=0,tex=None,nrm=None,ns=1,var=0,emit=None,es=1,scale=None,sheen=0,hsv=None):
    if n in MATS:return MATS[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;N=t.nodes;b=N['Principled BSDF'];L=t.links
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    out=None
    if col is not None:b.inputs['Base Color'].default_value=lin(col)
    uv=None
    if tex or nrm:
        uv=N.new('ShaderNodeUVMap');uv.uv_map='UVMap'
    if tex:
        i=N.new('ShaderNodeTexImage');i.image=img(tex);L.new(uv.outputs[0],i.inputs[0]);out=i.outputs[0]
        if hsv:
            h=N.new('ShaderNodeHueSaturation');h.inputs['Hue'].default_value,h.inputs['Saturation'].default_value,h.inputs['Value'].default_value=hsv;L.new(out,h.inputs['Color']);out=h.outputs[0]
    if var:  # faint uneven tone, so nothing is a flat colour
        tc=N.new('ShaderNodeNewGeometry');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=9;no.inputs['Detail'].default_value=6;L.new(tc.outputs['Position'],no.inputs['Vector'])
        mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=.7;mr.inputs['To Min'].default_value=1-var;mr.inputs['To Max'].default_value=1+var*.6;L.new(no.outputs[0],mr.inputs[0])
        mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1
        cs=[s for s in mx.inputs if s.type=='RGBA'];
        if out:L.new(out,cs[0])
        else:cs[0].default_value=lin(col)
        L.new(mr.outputs[0],cs[1]);out=[s for s in mx.outputs if s.type=='RGBA'][0]
    if out:L.new(out,b.inputs['Base Color'])
    if nrm:
        i=N.new('ShaderNodeTexImage');i.image=img(nrm,True);L.new(uv.outputs[0],i.inputs[0]);k=N.new('ShaderNodeNormalMap');k.uv_map='UVMap';k.inputs[0].default_value=ns;L.new(i.outputs[0],k.inputs[1]);L.new(k.outputs[0],b.inputs['Normal'])
    if emit is not None:
        b.inputs['Emission Color'].default_value=lin(emit);b.inputs['Emission Strength'].default_value=es
        if tex:L.new(out,b.inputs['Emission Color'])
    MATS[n]=m;return m
G=['P1'];DN=[1.0]
def grp(g,d=1.0):G[0]=g;DN[0]=d
def reg(o,m=None):
    if m is not None:o.data.materials.clear();o.data.materials.append(m)
    o['g']=G[0];o['dens']=DN[0]
    if o.name not in bpy.context.scene.collection.objects:bpy.context.scene.collection.objects.link(o)
    return o
def fromPy(n,vs,fs,m,uvs=None,smooth=True):
    me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs);o=bpy.data.objects.new(n,me);l=me.uv_layers.new(name='UVMap')
    if uvs:
        for p in me.polygons:
            for li in p.loop_indices:l.data[li].uv=uvs[me.loops[li].vertex_index]
    for p in me.polygons:p.use_smooth=smooth
    return reg(o,m)
def boxuv(me,s=1,grain='x'):
    l=me.uv_layers.get('UVMap') or me.uv_layers.new(name='UVMap')
    for p in me.polygons:
        n=p.normal;a=max(range(3),key=lambda i:abs(n[i]))
        for li in p.loop_indices:
            c=me.vertices[me.loops[li].vertex_index].co
            u,v=((c.y,c.z),(c.x,c.z),(c.x,c.y))[a]
            if grain=='x':u,v=v,u     # textures run their grain along v: this lays it along the first axis
            l.data[li].uv=(u/s+a*.37,v/s+a*.21)
def edgeSplit(me,ang=40):
    for p in me.polygons:p.use_smooth=True
    bm=bmesh.new();bm.from_mesh(me)
    for e in bm.edges:
        if len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(ang):e.smooth=False
    bm.to_mesh(me);bm.free()
def box(w,h,d,m,x,y,z,b=.003,seg=2,r=(0,0,0),uv=1,grain='z',par=None):
    me=bpy.data.meshes.new('box');bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(w,d,h),verts=bm.verts)
    b=min(b,w*.45,h*.45,d*.45)
    if b>0:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=b,segments=seg,profile=.5,affect='EDGES')
    bm.to_mesh(me);bm.free();boxuv(me,uv,grain);edgeSplit(me,50)
    me.transform(Matrix.Translation(V(x,y,z))@R(*r));return reg(bpy.data.objects.new('box',me),m)
def lathe(pr,m,x,y,z,seg=32,r=(0,0,0),sq=None):
    vs=[];fs=[];uvs=[];L=0;ln=[0]
    for i in range(1,len(pr)):L+=math.dist(pr[i],pr[i-1]);ln.append(L)
    for i,(ra,h) in enumerate(pr):
        for k in range(seg+1):
            a=k/seg*2*pi;vs.append((math.cos(a)*ra,math.sin(a)*ra,h));uvs.append((k/seg,ln[i]/L if L else 0))
    for i in range(len(pr)-1):
        for k in range(seg):
            a=i*(seg+1)+k;fs.append((a,a+1,a+seg+2,a+seg+1))
    o=fromPy('lathe',vs,fs,m,uvs);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.dissolve_degenerate(bm,dist=1e-6,edges=bm.edges);bm.to_mesh(o.data);bm.free()
    edgeSplit(o.data,45);o.data.transform(Matrix.Translation(V(x,y,z))@R(*r));return o
def cyl(rt,rb,h,m,x,y,z,seg=24,b=.002,r=(0,0,0)):
    b=min(b,h*.4,max(rt,rb)*.4);return lathe([(0,-h/2),(rb-b,-h/2),(rb,-h/2+b),(rt,h/2-b),(rt-b,h/2),(0,h/2)],m,x,y,z,seg,r)
def tube(pts,ra,m,seg=10,res=6,closed=False):
    P=[Vector(p) for p in pts];S=[]
    if len(P)>2:  # Catmull-Rom
        n=len(P)
        for i in range(n-1):
            p0=P[max(i-1,0)];p1=P[i];p2=P[i+1];p3=P[min(i+2,n-1)]
            for k in range(res):
                t=k/res;S.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
        S.append(P[-1])
    else:S=P
    vs=[];fs=[];uvs=[];up=None
    for i,p in enumerate(S):
        t=(S[min(i+1,len(S)-1)]-S[max(i-1,0)]).normalized()
        if up is None:up=t.orthogonal().normalized()
        up=(up-t*up.dot(t)).normalized();sd=t.cross(up)
        for k in range(seg):a=k/seg*2*pi;q=p+(up*math.cos(a)+sd*math.sin(a))*ra;vs.append(V(*q));uvs.append((k/seg,i/len(S)))
    for i in range(len(S)-1):
        for k in range(seg):a=i*seg+k;b=i*seg+(k+1)%seg;fs.append((a,b,b+seg,a+seg))
    fs.append(tuple(range(seg)));fs.append(tuple(range((len(S)-1)*seg,len(S)*seg)))
    o=fromPy('tube',vs,fs,m,uvs);fixN(o);edgeSplit(o.data,60);return o
def fixN(o):
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
def loft(rings,m,x,y,z,n=8,cap0=True,cap1=True,ry=0,sup=None):
    """rings: (w,d,r,h[,cx,cz]) rounded rectangles stacked in height"""
    vs=[];fs=[];N=4*(n+1)
    for q in rings:
        w,d,r,h=q[:4];cx,cz=(q[4:]+(0,0))[:2];r=min(r,w/2,d/2)
        for c,(sx,sz) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
            for k in range(n+1):
                a=(c+k/n)*pi/2;vs.append((cx+sx*(w/2-r)+math.cos(a)*r,-(cz+sz*(d/2-r)+math.sin(a)*r),h))
    for i in range(len(rings)-1):
        for k in range(N):a=i*N+k;b=i*N+(k+1)%N;fs.append((a,b,b+N,a+N))
    if cap0:fs.append(tuple(range(N)))
    if cap1:fs.append(tuple(range((len(rings)-1)*N,len(rings)*N)))
    o=fromPy('loft',vs,fs,m);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
    boxuv(o.data);edgeSplit(o.data,42);o.data.transform(Matrix.Translation(V(x,y,z))@R(0,ry,0));return o
def pic(w,h,m,x,y,z,r=(0,0,0),uv=(0,0,1,1)):
    """a printed plane facing +z in game space before rotation"""
    vs=[V(-w/2,-h/2,0),V(w/2,-h/2,0),V(w/2,h/2,0),V(-w/2,h/2,0)];o=fromPy('pic',vs,[(0,1,2,3)],m,[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])],False)
    o.data.transform(Matrix.Translation(V(x,y,z))@R(*r));return o
def quad(P,m,uvf):
    """arch surface: corners in game space, uv from game position in metres"""
    o=fromPy('quad',[V(*p) for p in P],[tuple(range(len(P)))],m,[uvf(*p) for p in P],False);return o
def asset(n,x,y,z,r=(0,0,0),s=1,hsv=None,keep=None):
    if n not in bpy.data.meshes:
        with bpy.data.libraries.load(D+'as/'+n+'.blend') as (a,b):b.objects=a.objects
        for o in b.objects:o.data.use_fake_user=True;o.data.name=n
    me=bpy.data.meshes[n].copy()
    if keep:
        bm=bmesh.new();bm.from_mesh(me);bmesh.ops.delete(bm,geom=[f for f in bm.faces if not keep(f.calc_center_median())],context='FACES');bm.to_mesh(me);bm.free()
        cs=[v.co for v in me.vertices];me.transform(Matrix.Translation(-Vector([(min(c[i] for c in cs)+max(c[i] for c in cs))/2 if i<2 else min(c[i] for c in cs) for i in range(3)])))
    if hsv:
        for i,m in enumerate(me.materials):
            k=m.name+'_h%s'%(hsv,)
            q=bpy.data.materials.get(k)
            if not q:
                q=m.copy();q.name=k;t=q.node_tree;b=[a for a in t.nodes if a.type=='BSDF_PRINCIPLED'][0];ls=b.inputs['Base Color'].links;h=t.nodes.new('ShaderNodeHueSaturation')
                h.inputs['Hue'].default_value,h.inputs['Saturation'].default_value,h.inputs['Value'].default_value=hsv
                if ls:t.links.new(ls[0].from_socket,h.inputs['Color'])
                else:h.inputs['Color'].default_value=b.inputs['Base Color'].default_value
                t.links.new(h.outputs[0],b.inputs['Base Color'])
            me.materials[i]=q
    s=(s,s,s) if not isinstance(s,tuple) else s
    me.transform(Matrix.Translation(V(x,y,z))@R(*r)@Matrix.Diagonal((s[0],s[2],s[1],1)));o=bpy.data.objects.new(n,me);return reg(o)
def cloth(vs,fs,m,cols,frames=45,uvs=None,press=0,shrink=0,pin=None,bend=.5,mass=.3,thick=.006,sub=1,stiff=8,quality=8):
    """let a sheet fall on the colliders and freeze it"""
    S=bpy.context.scene;o=fromPy('cloth',vs,fs,m,uvs);cm=[]
    for c in cols:
        k=c.modifiers.new('c','COLLISION');c.collision.thickness_outer=.006;c.collision.cloth_friction=20;cm.append(c)
    k=o.modifiers.new('cl','CLOTH');s=k.settings;s.quality=quality;s.mass=mass;s.tension_stiffness=s.compression_stiffness=stiff;s.shear_stiffness=stiff*.5;s.bending_stiffness=bend;s.shrink_min=shrink;s.air_damping=2
    if press:s.use_pressure=True;s.uniform_pressure_force=press
    if pin:
        g=o.vertex_groups.new(name='p');g.add(pin,1,'ADD');s.vertex_group_mass='p'
    k.collision_settings.distance_min=.006;k.collision_settings.use_self_collision=True;k.collision_settings.self_distance_min=.005;k.point_cache.frame_start=1;k.point_cache.frame_end=frames
    S.frame_start=1;S.frame_end=frames
    for f in range(1,frames+1):S.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));g_=o['g'],o['dens'];bpy.data.objects.remove(o)
    o=bpy.data.objects.new('cloth',me);reg(o);o['g'],o['dens']=g_
    for c in cm:c.modifiers.remove(c.modifiers['c'])
    if thick:q=o.modifiers.new('t','SOLIDIFY');q.thickness=thick;q.offset=0
    if sub:q=o.modifiers.new('s','SUBSURF');q.levels=sub
    if thick or sub:
        dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me
    for p in o.data.polygons:p.use_smooth=True
    return o
def grid(w,d,nx,nz,f):
    vs=[];uvs=[];fs=[]
    for j in range(nz+1):
        for i in range(nx+1):
            u=i/nx;v=j/nz;vs.append(V(*f((u-.5)*w,(v-.5)*d)));uvs.append((u*w,v*d))
    for j in range(nz):
        for i in range(nx):a=j*(nx+1)+i;fs.append((a,a+nx+1,a+nx+2,a+1))
    return vs,fs,uvs
def bag(w,d,nx,nz,x,y,z,t=.02,ry=0):
    """closed flat envelope (pillow, duvet)"""
    vs=[];fs=[];uvs=[];idx={}
    for s in(0,1):
        for j in range(nz+1):
            for i in range(nx+1):
                e=i in(0,nx) or j in(0,nz)
                if e and s:idx[s,i,j]=idx[0,i,j];continue
                a=(i/nx-.5)*w;b=(j/nz-.5)*d;c=math.cos(ry);q=math.sin(ry);idx[s,i,j]=len(vs);vs.append(V(x+a*c+b*q,y+(0 if e else(t/2 if s else -t/2)),z-a*q+b*c));uvs.append((i/nx*w,j/nz*d))
        for j in range(nz):
            for i in range(nx):
                f=(idx[s,i,j],idx[s,i,j+1],idx[s,i+1,j+1],idx[s,i+1,j]);fs.append(f if s else f[::-1])
    return vs,fs,uvs
def decimate(o,n):
    k=len(o.data.polygons)
    if k>n:
        q=o.modifiers.new('d','DECIMATE');q.ratio=n/k;dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me
    return o
def join(os_):
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_:o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0];bpy.ops.object.join();return os_[0]
