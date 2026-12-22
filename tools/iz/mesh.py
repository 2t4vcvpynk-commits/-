# scene.py -> m.npz : flat per-triangle arrays
import scene,kit,numpy as np
TX=['flat','wood','hino','plas','ston','qtil','wtil','stel','tata','clot','prt'];GN=['D','K','R','TD','SD','L0','L1','L2','L3','FAN']
o_=[];
for i,o in enumerate(kit.OUT):
    m=o['m'];n=len(o['T'])
    if not n:continue
    k,s=(m['e'] if m['e'] else (0,0));o_.append((o['T'],o['N'],o['U'],np.tile(m['t'],(n,1)),np.tile([m['r'],m['m'],k,s,m['gl']],(n,1)),np.full(n,TX.index(m['tex'])),np.full(n,GN.index(o['g'])),np.full(n,i)))
A=[np.concatenate([q[j] for q in o_]) for j in range(8)]
bad=~np.isfinite(A[0]).all((1,2))|~np.isfinite(A[1]).all((1,2));print('tris',len(bad),'bad',bad.sum(),'nanuv',(~np.isfinite(A[2])).sum())
A=[a[~bad] for a in A];PV=np.array([scene.rooms.PIV.get(g,(0,0,0)) for g in GN]);A[0]=A[0]-PV[A[6]][:,None]  # moving parts: local to their hinge
np.savez('m.npz',T=A[0].astype('f4'),N=A[1].astype('f4'),U=A[2].astype('f4'),t=A[3].astype('f4'),q=A[4].astype('f4'),x=A[5].astype('i4'),g=A[6].astype('i4'),o=A[7].astype('i4'),piv=np.array([kit_p for kit_p in [scene.rooms.PIV.get(g,(0,0,0)) for g in GN]]))
