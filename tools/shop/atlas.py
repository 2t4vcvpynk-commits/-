import numpy as np,xatlas,time,json,sys,math,multiprocessing as mp
import os;SH=os.environ['SH'];WD=os.path.dirname(os.path.abspath(__file__))+'/w/'+SH+'/';RES=int(os.environ.get('LMR','2048'));t0=time.time();Z=np.load(WD+'m.npz');K=np.load(WD+'keep.npz');k=K['k'];T=Z['T'][k];g=Z['g'][k];o=Z['o'][k];q=Z['q'][k];d=K['d'][k];N=Z['N'][k]
A_={'A':g>=0}
def one(nm):
    s=np.nonzero(A_[nm])[0];ids=[];
    b=np.r_[0,np.nonzero(np.diff(o[s]))[0]+1,len(s)];L=[s[b[i]:b[i+1]] for i in range(len(b)-1)];sc=[];tot=0
    for f in L:
        t=T[f];a=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;D=(d[f]*a).sum()/max(a.sum(),1e-9);e=np.ptp(t.reshape(-1,3),axis=0);sz=np.sort(e)[1]
        w=float(np.clip(1.7/D,.55,1.5))*(1.0 if sz>.35 else .8 if sz>.12 else .62)
        if q[f[0],3]>0 or q[f[0],4]>0:w*=.12      # shines by itself / glass
        if q[f[0],1]>.5:w*=.75                    # metal shows little of its light map
        if e[1]<.05 and sz>2:w=max(w,.95)
        w*=(.55 if sz<.25 else 1)
        sc.append(w);tot+=a.sum()*w*w
    def run(tpu):
        A=xatlas.Atlas()
        for f,w in zip(L,sc):
            P,inv=np.unique(np.round(T[f].reshape(-1,3),5),axis=0,return_inverse=True);A.add_mesh((P*w).astype('f4'),inv.reshape(-1,3).astype('u4'))
        co=xatlas.ChartOptions();co.max_iterations=1;co.normal_deviation_weight=2.0;co.max_cost=2.5;po=xatlas.PackOptions();po.resolution=RES;po.padding=2;po.texels_per_unit=tpu;po.bilinear=True;po.blockAlign=False;po.rotate_charts=True;A.generate(co,po);return A
    tpu=math.sqrt(RES**2*.60/tot)
    for it in range(14):
        A=run(tpu);print(nm,'tpu %.1f n %d charts %d'%(tpu,A.atlas_count,A.chart_count),round(time.time()-t0,1),flush=True)
        if A.atlas_count<=1:break
        tpu*=.95
    uv=np.zeros((len(T),3,2),'f4')
    for i,f in enumerate(L):
        vm,ix,u=A[i];uv[f]=(u[ix.ravel()]*np.array([A.width,A.height])/RES).reshape(-1,3,2)
    print(nm,'area',round(tot),'util',A.utilization,A.width,A.height);np.save(WD+f'lm_{nm}.npy',uv[s]);return nm
if __name__=='__main__':
    P=[mp.Process(target=one,args=(n,)) for n in A_];[p.start() for p in P];[p.join() for p in P]
    uv=np.zeros((len(T),3,2),'f4')
    for n in A_:uv[A_[n]]=np.load(WD+f'lm_{n}.npy')
    np.save(WD+'lm.npy',uv);print('done',round(time.time()-t0,1))
