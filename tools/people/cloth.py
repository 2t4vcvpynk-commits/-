# garments: cut from the body, enlarged and dropped onto it with Blender's cloth solver -> real folds
import bpy,bmesh,sys;from body import *;from mathutils import Vector as Ve;from mathutils.bvhtree import BVHTree
def nrm(P,F3):
    n=np.zeros_like(P);t=np.asarray(F3);f=np.cross(P[t[:,1]]-P[t[:,0]],P[t[:,2]]-P[t[:,0]])
    for k in range(3):np.add.at(n,t[:,k],f)
    return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
def tris(Fs):return np.array([(f[0],f[a],f[a+1]) for f in Fs for a in range(1,len(f)-1)])
BF=[F[i] for i,g in enumerate(G) if g=='body']
def b2(v):return(v[0],-v[2],v[1])
def sim(X,pick,ease,frames=36,grow=.05,sub=1,pin=None,stiff=8,bend=.6,mass=.2,relax=12,push=.004,warp=None,seed=1,extrude=None):
    """pick(c)->bool on face centres (metres, bind pose), ease(p,n)->offset; returns verts, faces, src (nearest body vertex)"""
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
    vs=sorted({j for f in BF for j in f});ix={v:k for k,v in enumerate(vs)};P=X[vs];Fb=[tuple(ix[j] for j in f) for f in BF];Nb=nrm(P,tris(Fb))
    bm=bpy.data.meshes.new('body');bm.from_pydata([b2(p) for p in P],[],Fb);bo=bpy.data.objects.new('body',bm);sc.collection.objects.link(bo);c=bo.modifiers.new('c','COLLISION');bo.collision.thickness_outer=.003;bo.collision.cloth_friction=8;bo.collision.damping=.9
    keep=[f for f in Fb if pick(P[list(f)].mean(0))];gv=sorted({j for f in keep for j in f});gi={v:k for k,v in enumerate(gv)}
    Q=P[gv]+Nb[gv]*ease(P[gv],Nb[gv])[:,None];Fg=[tuple(gi[j] for j in f) for f in keep]
    m=bpy.data.meshes.new('g');m.from_pydata([tuple(q) for q in Q],[],Fg);g=bmesh.new();g.from_mesh(m)
    if sub:bmesh.ops.subdivide_edges(g,edges=g.edges[:],cuts=sub,use_grid_fill=True,smooth=.6)
    g.to_mesh(m);g.free();Q=np.array([v.co[:] for v in m.vertices]);Fg=[tuple(p.vertices) for p in m.polygons]
    # even out: cloth does not follow the hollows of the body
    nb=[set() for _ in Q];edge={}
    for f in Fg:
        for a in range(len(f)):
            i,j=f[a],f[(a+1)%len(f)];nb[i].add(j);nb[j].add(i);k=(min(i,j),max(i,j));edge[k]=edge.get(k,0)+1
    bd=np.zeros(len(Q),bool)
    for (i,j),n in edge.items():
        if n==1:bd[i]=bd[j]=1
    bvh=BVHTree.FromPolygons([Ve(p) for p in P],Fb);nbl=[np.array(sorted([k for k in s if bd[k]] if bd[i] else s)) if len(s) else np.array([i]) for i,s in enumerate(nb)];nbl=[a if len(a) else np.array([i]) for i,a in enumerate(nbl)]
    def out(Q,d):
        for i,q in enumerate(Q):
            l,n,_,h=bvh.find_nearest(Ve(q))
            if l is None:continue
            s=(Ve(q)-l).dot(n)
            if s<d:Q[i]=np.array(l+n*d)
        return Q
    for it in range(relax):
        A=np.array([Q[a].mean(0) for a in nbl]);Q=Q*.45+A*.55
        if it%4==3:Q=out(Q,push+.002)
    if warp is not None:Q=warp(Q)
    Q=out(Q,push)
    for k,v in enumerate(m.vertices):v.co=b2(Q[k])
    r=np.random.RandomState(seed)
    o=bpy.data.objects.new('g',m);sc.collection.objects.link(o);vg=o.vertex_groups.new(name='pin');pw=pin(Q) if pin else np.zeros(len(Q))
    for i,w in enumerate(pw):
        if w>0:vg.add([i],float(w),'REPLACE')
    cl=o.modifiers.new('cl','CLOTH');s=cl.settings;s.quality=6;s.mass=mass;s.tension_stiffness=s.compression_stiffness=stiff;s.shear_stiffness=stiff*.5;s.bending_stiffness=bend;s.air_damping=3;s.shrink_min=-grow;s.vertex_group_mass='pin';s.pin_stiffness=1
    cl.collision_settings.collision_quality=3;cl.collision_settings.distance_min=.004;cl.collision_settings.use_self_collision=True;cl.collision_settings.self_distance_min=.003;cl.point_cache.frame_end=frames+2
    for f in range(1,frames+1):sc.frame_set(f)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();R=np.array([(v.co.x,v.co.z,-v.co.y) for v in e.vertices]);R=out(R,push*.8)
    return R,Fg,bd,(P,Fb)
