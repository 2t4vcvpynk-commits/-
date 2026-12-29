# scene -> w/<shop>/m.npz : flat per-triangle arrays
import importlib,sys,numpy as np,json,os
import lib;S=importlib.import_module(lib.SH);import lights;lights.save()
TX=['flat','wood','hino','plas','ston','qtil','wtil','stel','tata','clot','prt','vinl','conc','leat','bric','cobb','rubb','ashl','slat','gras'];o_=[]
for i,o in enumerate(lib.OUT):
    m=o['m'];n=len(o['T'])
    if not n:continue
    k,s=(m['e'] if m['e'] else (7 if m.get('pr') else 0,0));o_.append((o['T'],o['N'],o['U'],np.tile(m['t'],(n,1)),np.tile([m['r'],m['m'],k,s,m['gl']],(n,1)),np.full(n,TX.index(m['tex'])),np.full(n,o['g']),np.full(n,i)))
A=[np.concatenate([q[j] for q in o_]) for j in range(8)];bad=~np.isfinite(A[0]).all((1,2))|~np.isfinite(A[1]).all((1,2));A=[a[~bad] for a in A]
W=lib.D+'w/'+lib.SH+'/';np.savez(W+'m.npz',T=A[0].astype('f4'),N=A[1].astype('f4'),U=A[2].astype('f4'),t=A[3].astype('f4'),q=A[4].astype('f4'),x=A[5].astype('i4'),g=A[6].astype('i4'),o=A[7].astype('i4'),piv=np.zeros((12,3)))
json.dump(dict(stand=S.STAND,probe=S.PROBE,bounds=S.BOUNDS,views=S.VIEWS,out=getattr(S,'OUT_',None)),open(W+'meta.json','w'));print(lib.SH,'tris',len(A[0]),'bad',bad.sum(),'objects',len(o_),'lights',len(lights.L))
