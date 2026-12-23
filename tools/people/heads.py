# the cast: shape + paint of every head, brought into the rig's space, with expression morphs
from paint import *;from body import *;import sys,json
e_=lambda **k:k
EYE={'eyes/|-eye-scale-incr':.35,'eyes/|-eye-height2-incr':.35,'eyes/|-eye-height1-incr':.25}
fw=lambda age,wt,**k:{**macro(1,age,-.2,wt,.85),'nose/nose-scale-horiz-decr':.3,'chin/chin-width-decr':.3,'mouth/mouth-angles-up':.25,**k}
H_=dict(
 f1=(1,{**fw(0,-.3),'eyes/|-eye-scale-incr':.45,'eyes/|-eye-height2-incr':.45,'eyes/|-eye-height1-incr':.35,'nose/nose-point-up':.3,'mouth/mouth-scale-horiz-decr':.15,'mouth/mouth-lowerlip-volume-incr':.3,'head/head-oval':.3,'head/head-scale-horiz-incr':.12,'cheek/|-cheek-volume-incr':.25},dict(blush=.5,lip=0xc0655f,browk=.75,browth=.75,brow=0x4a3428,skin=0xf0c8ac,liner=.8,shadow=.06)),
 f2=(1,{**fw(.12,-.35),**EYE,'eyes/|-eye-corner2-up':.3,'head/head-oval':.5,'nose/nose-scale-vert-incr':.2,'mouth/mouth-scale-horiz-incr':.1,'cheek/|-cheek-bones-incr':.3},dict(seed=5,blush=.35,lip=0xb5524e,browk=.85,browth=.8,brow=0x3a2820,skin=0xeec2a2,liner=1,shadow=.08)),
 f3=(1,{**fw(.03,.0),**EYE,'head/head-round':.45,'nose/nose-point-up':.4,'nose/nose-scale-vert-decr':.2,'eyes/|-eye-trans-out':.15,'cheek/|-cheek-volume-incr':.4,'mouth/mouth-upperlip-volume-incr':.2},dict(seed=8,blush=.6,lip=0xc87068,browk=.7,browth=.9,brow=0x4a3224,skin=0xefc5a6,liner=.5,shadow=.03)),
 f4=(1,{**fw(.30,-.1),'eyes/|-eye-scale-incr':.2,'eyes/|-eye-height2-incr':.2,'head/head-rectangular':.15,'nose/nose-hump-incr':.1,'mouth/mouth-lowerlip-volume-incr':.2},dict(seed=12,age=.15,blush=.3,lip=0xa8484a,browk=.8,browth=.7,brow=0x3a2c24,skin=0xe8b896,liner=.8,shadow=.08)),
 f5=(1,{**fw(.62,.25),'eyes/|-eye-scale-incr':.2,'chin/chin-width-decr':.1,'cheek/|-cheek-volume-incr':.3},dict(seed=15,age=.6,blush=.5,lip=0xb03a40,lipk=.85,browk=.8,browth=.6,brow=0x3a2a20,skin=0xe6b492,liner=1,shadow=.14)),
 m1=(0,{**macro(0,.05,0,-.1,.8),'eyes/|-eye-scale-incr':.25,'eyes/|-eye-height2-incr':.25,'nose/nose-scale-horiz-decr':.2,'chin/chin-prominent-incr':.2},dict(seed=1,skin=0xe2b08c,stub=.5,lip=0xa8655a,lipk=.55)),
 m2=(0,{**macro(0,0,-.3,-.4,.85),'eyes/|-eye-scale-incr':.35,'eyes/|-eye-height2-incr':.3,'nose/nose-scale-horiz-decr':.35,'head/head-oval':.4,'chin/chin-width-decr':.3,'nose/nose-scale-vert-incr':.15},dict(seed=21,skin=0xe8b896,stub=.18,lip=0xb87066,lipk=.55,browth=.85)),
 m3=(0,{**macro(0,.12,.4,.1,.85),'eyes/|-eye-scale-incr':.1,'head/head-square':.35,'chin/chin-width-incr':.25,'nose/nose-scale-horiz-incr':.1,'cheek/|-cheek-bones-incr':.3},dict(seed=24,skin=0xcf9a72,stub=.7,lip=0x9a5a4c,lipk=.5,browth=1.25)),
 m4=(0,{**macro(0,.0,.1,-.1,.75),'eyes/|-eye-scale-incr':.3,'eyes/|-eye-height2-incr':.25,'eyes/|-eye-corner2-up':.25,'nose/nose-scale-horiz-decr':.25,'nose/nose-scale-depth-incr':.2,'chin/chin-triangle':.3,'mouth/mouth-scale-horiz-incr':.1},dict(seed=27,skin=0xe0aa82,stub=.3,lip=0xae6a5e,lipk=.55,browth=1.05)),
 o1=(0,macro(0,.8,0,.4,1),dict(seed=2,skin=0xd8a27c,stub=1,age=1,lip=0x9a5f55,lipk=.5,brow=0x4a4038)),
 o2=(0,{**macro(0,.62,-.2,-.35,.9),'eyes/|-eye-scale-incr':.15,'head/head-oval':.3,'cheek/|-cheek-inner-decr':.4,'nose/nose-scale-vert-incr':.2,'mouth/mouth-scale-horiz-incr':.1},dict(seed=31,skin=0xdba884,stub=.9,age=.8,lip=0x9a6258,lipk=.45,brow=0x4a4440)),
 o3=(0,{**macro(0,.42,.5,.35,.9),'head/head-square':.4,'chin/chin-width-incr':.35,'eyes/|-eye-scale-decr':.1,'eyebrows/eyebrows-angle-down':.3,'nose/nose-scale-horiz-incr':.2,'neck/neck-scale-horiz-incr':.3},dict(seed=34,skin=0xcb946c,stub=1.1,age=.5,lip=0x8e5448,lipk=.5,browth=1.4)),
)
U='expression/units/asian/'
MO=[('blink',{U+'eye-left-closure':1.,U+'eye-right-closure':1.}),
 ('smile',{U+'mouth-corner-puller':.75,U+'mouth-retraction':.15,U+'eye-left-slit':.35,U+'eye-right-slit':.35}),
 ('open',{U+'mouth-open':.8}),
 ('down',{U+'eyebrows-left-down':1.,U+'eyebrows-right-down':1.,U+'eye-left-slit':.25,U+'eye-right-slit':.25,U+'mouth-compression':.4}),
 ('up',{U+'eyebrows-left-up':.9,U+'eyebrows-right-up':.9,U+'eye-left-opened-up':.8,U+'eye-right-opened-up':.8}),
 ('sad',{U+'eyebrows-left-inner-up':1.,U+'eyebrows-right-inner-up':1.,U+'mouth-depression':.6}),
 ('teeth',{U+'mouth-retraction':.8,U+'mouth-part-later':.7,U+'mouth-upward-retraction':.5})]
REF={**macro(0,0,0,-.1,.8)}
def eyeof(V):
    q=V[[j for i,g in enumerate(G) if g=='helper-l-eye' for j in F[i]]];return (q.min(0)+q.max(0))/2,((q.max(0)-q.min(0))/2).max()
HS=.1035
def h2r(P,E,hs=HS):return np.stack([P[...,0]*hs,1.622+(P[...,1]-E[1])*hs,(P[...,2]-.35)*hs+.018],-1)   # head units -> rig
def fitd(T,fem):return fit(shape(T),head=HS)
if __name__=='__main__':
    ref=shape(REF);Er,_=eyeof(ref);Rr=h2r(ref,Er)
    for n in sys.argv[1:] or H_:
        fem,T,k=H_[n];h=Head(T);V=h.V;E=h.E;im=h.paint(fem=fem,**k);a=np.clip(np.maximum(h.scalp,h.br if 0 else 0),0,1)
        Image.fromarray(np.dstack([im,(255-a*255).astype('uint8')])).save(f'hx_{n}.png')
        # rig space, with the skull shared by everybody (hair fits all) and the chest of the body
        X=fitd(T,fem);B=np.load(f'X{"f" if fem else "m"}.npy');P=h2r(V,E)
        w=sm(E[1]+.35,E[1]+.75,V[:,1])*1.;b=sm(-.15,-.55,V[:,2])*sm(E[1]-.8,E[1]-.3,V[:,1]);w=np.maximum(w,b)[:,None]
        Y=X*(1-w)+Rr*w;q=sm(1.535,1.475,Y[:,1])[:,None];Y=Y*(1-q)+B*q
        M=[]
        for nm,t in MO:
            d=np.zeros_like(V)
            for a_,c in t.items():i,dd=target(a_);d[i]+=dd*c
            M.append(d*HS)
        np.savez(f'hx_{n}.npz',Y=Y,V=V,M=np.array(M),uv=h.uv,vs=h.vs,fi=h.fi,tri=h.tri,E=h2r(E,E),er=h.er*HS,Eh=E);print(n,flush=True)
