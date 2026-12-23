# people for the shop-window pictures: the game's own figures, posed and baked down to a plain mesh
import gzip,json,struct,numpy as np,math,os
PD='/home/user/-/public/onope/people/';TD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../rb/out/')
J=[(None,(0,.93,0),0,0),(0,(0,0,0),0,0),(1,(0,.22,0),0,0),(2,(0,.27,0),0,0),(3,(0,.086,0),0,0)]
def rx(a):c,s=math.cos(a),math.sin(a);return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1.]])
def ry(a):c,s=math.cos(a),math.sin(a);return np.array([[c,0,s,0],[0,1,0,0],[-s,0,c,0],[0,0,0,1.]])
def rz(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0,0],[s,c,0,0],[0,0,1,0],[0,0,0,1.]])
def tr(*p):m=np.eye(4);m[:3,3]=p;return m
def rig(q):
    g=lambda k:q.get(k,0);M=[None]*21;hips=tr(0,.93,0)@rx(g('hip'));sp=hips@rx(g('spine'));ch=sp@tr(0,.22,0)@rx(g('chest'))@ry(g('twist'));nk=ch@tr(0,.27,0);hd=nk@tr(0,.086,0)@ry(g('hy'))@rx(g('hp'));M[0:5]=[hips,sp,ch,nk,hd]
    for i,s in enumerate((-1,1)):
        k='RL'[i];S=ch@tr(s*.185,.225,0)@rx(g('sh'+k))@rz(s*(.165+g('so'+k)));e=S@tr(0,-.29,0)@rx(g('el'+k))@rz(-s*g('ei'+k));h=e@tr(0,-.255,0)@rx(g('wr'+k));f=h@tr(0,-.078,.004)@ry(s*.8)@rx(g('fi'));M[5+i],M[7+i],M[9+i],M[11+i]=S,e,h,f;M[19+i]=f@tr(0,-.034,0)@rx(g('fi')*.8)
        t=hips@tr(s*.088,-.04,0)@rx(g('th'+k))@rz(s*g('to'+k));n=t@tr(0,-.45,0)@rx(g('kn'+k));a=n@tr(0,-.43,0)@rx(g('an'+k));M[13+i],M[15+i],M[17+i]=t,n,a
    return M
R0=[np.linalg.inv(m) for m in rig({})]
C={}
def load(i,lod=0):
    if (i,lod) in C:return C[i,lod]
    b=gzip.open(PD+f'av_{i}.bin.gz').read();n=struct.unpack('<I',b[:4])[0];H=json.loads(b[4:4+n]);o=4+n;e=H['l'][lod]
    A=lambda k,t,w:np.frombuffer(b,t,e[k][1]//1 if False else e[k][1],o+e[k][0]).reshape(-1,w)
    r=(A('p','<i2',3)*2.2/32767,A('b','u1',4),A('w','u1',4)/255.,A('i','<u2',3),A('u','<u2',2)/65535.);C[i,lod]=r;return r
SIT=dict(thR=-1.5,thL=-1.5,knR=1.45,knL=1.45,toR=.09,toL=.09,spine=.10,chest=.08)
def pose(kind):
    if kind=='sit':return dict(SIT,shR=-.75,shL=-.7,elR=-.95,elL=-1.0,eiR=.35,eiL=.35,hp=.15,fi=-.7)
    if kind=='eat':return dict(SIT,shR=-.95,shL=-.6,elR=-1.5,elL=-1.05,eiR=.5,eiL=.3,hp=.28,spine=.2,fi=-1.)
    if kind=='talk':return dict(SIT,shR=-.5,shL=-.65,elR=-1.25,elL=-1.,eiR=.4,eiL=.45,hy=.55,twist=.15,hp=-.02,fi=-.6)
    if kind=='work':return dict(shR=-.55,shL=-.5,elR=-.95,elL=-.9,eiR=.35,eiL=.35,hp=.35,spine=.08,fi=-.8)
    if kind=='cut':return dict(shR=-1.0,shL=-.8,elR=-.9,elL=-1.,eiR=.4,eiL=.5,hp=.3,spine=.05,fi=-1.)
    if kind=='pick':return dict(shR=-1.2,shL=-.05,elR=-.5,elL=-.4,hp=.1,hy=-.1,thL=-.1,fi=-.6,soR=-.05)
    if kind=='read':return dict(shR=-.45,shL=-.45,elR=-1.45,elL=-1.45,eiR=.6,eiL=.6,hp=.5,chest=.05,fi=-1.1)
    if kind=='walk':return dict(shR=-.3,shL=.3,elR=-.4,elL=-.25,thR=.32,knR=.35,thL=-.36,knL=.12,anR=.1,fi=-.6)
    return dict(shR=.03,shL=.02,elR=-.15,elL=-.18,hp=.05,thR=.05,fi=-.6)
def figure(i,kind,lod=0):
    """vertices in game axes (y up, facing +z, feet or, when seated, the seat at y 0), triangles, uv"""
    p,b,w,t,u=load(i,lod);M=[m@r for m,r in zip(rig(pose(kind)),R0)];M=np.stack(M);P=np.c_[p,np.ones(len(p))];v=np.zeros((len(p),3))
    ws=w/np.maximum(w.sum(1,keepdims=True),1e-6)
    for k in range(4):v+=ws[:,k:k+1]*np.einsum('nij,nj->ni',M[b[:,k]],P)[:,:3]
    if kind in('sit','eat','talk'):v[:,1]-=.80
    return v,t,u,TD+i+'.png'
