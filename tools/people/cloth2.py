# garments cut from the body, made roomy and dropped onto it with a cloth solver -> real folds
import bpy,bmesh,sys;from body import *;from mathutils import Vector as Ve;from mathutils.bvhtree import BVHTree
from cloth import nrm,tris,b2
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
BFi=[i for i,g in enumerate(G) if g=='body'];BF=[F[i] for i in BFi]
def bodym(X):
    vs=sorted({j for f in BF for j in f});ix={v:k for k,v in enumerate(vs)};return X[vs],[tuple(ix[j] for j in f) for f in BF],WT[vs],np.array(vs)
class Arm:   # coordinates along one arm of the bind pose: v = distance below the shoulder joint, side of the line that parts arm from chest
    def __init__(s,abd=ABD,sx=.185,sy=1.375):s.u=np.array([np.sin(abd),-np.cos(abd),0]);s.a=np.array([sx,sy,0]);
    def v(s,P):q=np.stack([np.abs(P[...,0]),P[...,1],P[...,2]],-1);return (q-s.a)@s.u
A_=Arm()
ZN=.022
def build(X,B,pick,ease,cuts,merge=.013,sub=1,relax=14,push=.004,warp=None,ring=None):
    P,Fb,W,vs=B;Nb=nrm(P,tris(Fb));Wa=W[:,5:13].sum(1);ff=[f for f in Fb if pick(P[list(f)].mean(0),Wa[list(f)].mean())]
    gv=sorted({j for f in ff for j in f});gi={v:k for k,v in enumerate(gv)};bm=bmesh.new();la=bm.verts.layers.float.new('arm')
    V=[]
    for j in gv:v=bm.verts.new(P[j]);v[la]=float(Wa[j]);V.append(v)
    for f in ff:bm.faces.new([V[gi[j]] for j in f])
    for p,n,arm in cuts:
        g=[f for f in bm.faces if arm is None or (arm==0 and np.mean([v[la] for v in f.verts])<.5) or (arm!=0 and abs(f.calc_center_median().x)>.17 and np.mean([v[la] for v in f.verts])>.5 and np.sign(f.calc_center_median().x)==arm)]
        gs=set(g);ge={e for f in g for e in f.edges};gvv={v for f in g for v in f.verts};bmesh.ops.bisect_plane(bm,geom=list(gs)+list(ge)+list(gvv),dist=1e-5,plane_co=p,plane_no=n,clear_outer=True)
    bv0=BVHTree.FromPolygons([Ve(p) for p in P],Fb)
    if ring:   # the hole for the neck: an ellipse (rx, back, front), seen from above
        rx,rb,rf=ring;zc=ZN;el=lambda x,z:np.hypot(x/rx,(z-zc)/(rf if z>zc else rb))
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().y>1.33 and (el(f.calc_center_median().x,f.calc_center_median().z)<1 or (abs(f.calc_center_median().x)<.12 and f.calc_center_median().y>(1.462 if f.calc_center_median().z>.03 else 1.50)))],context='FACES')
        for v in bm.verts:
            if v.is_boundary and v.co.y>1.33 and v.link_faces:
                k=el(v.co.x,v.co.z)
                if .5<k<1.6:
                    x,z=v.co.x/k,zc+(v.co.z-zc)/k;h=bv0.ray_cast(Ve((x,1.495 if z>ZN else 1.53,z)),Ve((0,-1,0)),.4)
                    if h[0] is not None and h[0].y<1.53:v.co=(x,h[0].y,z)
    # keep the largest piece
    bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=merge*.55);seen=set();best=[]
    for v in bm.verts:
        if v in seen:continue
        st=[v];seen.add(v);c=[]
        while st:
            q=st.pop();c.append(q)
            for e in q.link_edges:
                o=e.other_vert(q)
                if o not in seen:seen.add(o);st.append(o)
        if len(c)>len(best):best=c
    bs=set(best);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v not in bs],context='VERTS')
    # even edge length
    for it in range(3):
        sh=[e for e in bm.edges if e.calc_length()<merge*.62 and not e.is_boundary and not any(v.is_boundary for v in e.verts)]
        if sh:bmesh.ops.collapse(bm,edges=sh,uvs=False)
        lg=[e for e in bm.edges if e.calc_length()>merge*1.7]
        if lg:bmesh.ops.subdivide_edges(bm,edges=lg,cuts=1)
        bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]);bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.4,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bm.normal_update();bm.verts.index_update();Q=np.array([v.co[:] for v in bm.verts]);arm=np.array([v[la] for v in bm.verts]);Fg=[tuple(v.index for v in f.verts) for f in bm.faces];bd=np.array([v.is_boundary for v in bm.verts])
    N=np.array([v.normal[:] for v in bm.verts]);nb=[[e.other_vert(v).index for e in v.link_edges if (e.is_boundary or not v.is_boundary)] or [v.index] for v in bm.verts];bm.free()
    bvh=BVHTree.FromPolygons([Ve(p) for p in P],Fb);out=mkout(bvh);es=np.maximum(ease(Q,arm),.002);Q=Q+N*es[:,None]
    nb=[np.array(a) for a in nb]
    for it in range(relax):
        A=np.array([Q[a].mean(0) for a in nb]);Q=np.where(bd[:,None],Q*.7+A*.3,Q*.45+A*.55)
        if it%4==3:Q=out(Q,push+es*.55)
    Q=out(Q,push+es*.5)
    if warp is not None:Q=warp(Q,arm)
    m=bpy.data.meshes.new('t');m.from_pydata([tuple(q) for q in Q],[],Fg);g=bmesh.new();g.from_mesh(m);la=g.verts.layers.float.new('arm');g.verts.ensure_lookup_table()
    for i,v in enumerate(g.verts):v[la]=float(arm[i])
    for k in range(sub):bmesh.ops.subdivide_edges(g,edges=g.edges[:],cuts=1,use_grid_fill=True,smooth=.5)
    g.normal_update();g.verts.index_update();Q=np.array([v.co[:] for v in g.verts]);arm=np.array([v[la] for v in g.verts]);Fg=[tuple(v.index for v in f.verts) for f in g.faces];bd=np.array([v.is_boundary for v in g.verts]);g.free();return out(Q,push),Fg,arm,bd
def mkout(bvh):
    def out(Q,d):
        d=np.broadcast_to(d,(len(Q),)).astype(float);Q=Q.copy()
        for i,q in enumerate(Q):
            l,n,_,h=bvh.find_nearest(Ve(q))
            if l is None:continue
            s=(Ve(q)-l).dot(n)
            if s<d[i]:Q[i]=np.array(q)+np.array(n)*(d[i]-s)
        return Q
    return out
def drape(Q,Fg,colliders,frames=34,grow=.06,stiff=8,bend=.5,mass=.2,pin=None,push=.0035,q=6,selfc=True,wind=0,air=3):
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;Pc=[];Fc=[]
    for P,Fb in colliders:
        bm=bpy.data.meshes.new('b');bm.from_pydata([b2(p) for p in P],[],Fb);bo=bpy.data.objects.new('b',bm);sc.collection.objects.link(bo);bo.modifiers.new('c','COLLISION');bo.collision.thickness_outer=.003;bo.collision.cloth_friction=6;bo.collision.damping=.9
        k=len(Pc);Pc+=[Ve(p) for p in P];Fc+=[tuple(j+k for j in f) for f in Fb]
    bvh=BVHTree.FromPolygons(Pc,Fc);out=mkout(bvh)
    m=bpy.data.meshes.new('g');m.from_pydata([b2(p) for p in Q],[],Fg);o=bpy.data.objects.new('g',m);sc.collection.objects.link(o);vg=o.vertex_groups.new(name='pin');pw=pin if pin is not None else np.zeros(len(Q))
    for i,w in enumerate(pw):
        if w>0:vg.add([i],float(w),'REPLACE')
    cl=o.modifiers.new('cl','CLOTH');s=cl.settings;s.quality=q;s.mass=mass;s.tension_stiffness=s.compression_stiffness=stiff;s.shear_stiffness=stiff*.5;s.bending_stiffness=bend;s.air_damping=air;s.shrink_min=-grow;s.vertex_group_mass='pin';s.pin_stiffness=1
    cs=cl.collision_settings;cs.collision_quality=3;cs.distance_min=.004;cs.use_self_collision=selfc;cs.self_distance_min=.003;cl.point_cache.frame_end=frames+2
    for f in range(1,frames+1):sc.frame_set(f)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();R=np.array([(v.co.x,v.co.z,-v.co.y) for v in e.vertices]);return out(R,push)

def calm(P,T,bd,lo=.0024,hi=.0045,spots=()):   # iron out the pin-sized pinches a solver leaves at mesh poles, keep the real folds
    import scipy.sparse as sp;T=np.asarray(T);e=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]);n=len(P);key,ct=np.unique(np.sort(e,1),axis=0,return_counts=True);b=key[ct==1]
    # the diagonal of every quad is left out by weight; edges are smoothed along themselves
    mk=lambda k:(lambda A:sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A)(sp.coo_matrix((np.ones(len(k)*2),(np.r_[k[:,0],k[:,1]],np.r_[k[:,1],k[:,0]])),(n,n)).tocsr())
    L,Lb=mk(key),mk(b);B=np.zeros(n,bool);B[b.ravel()]=1;P=P.copy();S=lambda P,k:P+np.where(B[:,None],k*(Lb@P-P),k*(L@P-P))
    c=np.linalg.norm(L@P-P,axis=1)*(~B);w=np.clip((c-lo)/(hi-lo),0,1)
    for _ in range(5):w=np.maximum(w,.80*(L@w))
    for q in spots:w=np.maximum(w,np.clip(1.6-np.linalg.norm(P-q,axis=1)/.030,0,1)*(~B)*1.)
    for _ in range(12 if not len(spots) else 40):P=P+w[:,None]*(S(P,.6)-P)
    for _ in range(6):P=np.where(B[:,None],P+.5*(Lb@P-P),P)
    for k in(.5,-.53)*2:P=S(P,k)
    return P
