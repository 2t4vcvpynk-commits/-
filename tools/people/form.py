# the shoulders get a natural slope, and clothes are laid over a dress form (hollows bridged as cloth does), not over bare anatomy
import numpy as np,scipy.ndimage as nd
from scipy.spatial import ConvexHull
def slope(X,mask,line=((.055,1.478),(.10,1.452),(.15,1.428),(.20,1.404),(.25,1.36))):
    X=X.copy();P=X[mask];ax=np.abs(P[:,0]);b=np.linspace(.05,.26,43);top=np.array([P[(np.abs(ax-c)<.008)&(P[:,1]<1.53)&(P[:,1]>1.2)][:,1].max(initial=1.32) for c in b]);top=nd.gaussian_filter1d(top,1.5)
    ln=np.interp(b,[l[0] for l in line],[l[1] for l in line]);ln=nd.gaussian_filter1d(ln,2);y0=1.30;k=np.minimum(1,(ln-y0)/np.maximum(top-y0,.02));ax=np.abs(X[:,0]);kk=np.interp(ax,b,k);w=np.clip((ax-.050)/.03,0,1)*(X[:,1]<1.53)*np.clip((.29-ax)/.04,0,1)
    y=X[:,1];X[:,1]=np.where((y>y0)&(y<1.53),y+w*((y-y0)*kk+y0-y),y);print('shoulder top',top[::8].round(3),'->',(y0+(top-y0)*k)[::8].round(3));return X
def form(P,Wa,y0=.88,y1=1.42,zc=-.004):
    ys=np.arange(y0-.03,y1+.02,.01);th=np.linspace(-np.pi,np.pi,121);R=np.zeros((len(ys),121));T=P[Wa<.35]
    for i,y in enumerate(ys):
        q=T[np.abs(T[:,1]-y)<.016][:,[0,2]]
        h=q[ConvexHull(q).vertices]-[0,zc]
        n=np.roll(h,-1,0)-h;D=np.stack([np.sin(th),np.cos(th)],1);r=np.full(121,1e9)
        c=h[:,0]*n[:,1]-h[:,1]*n[:,0]
        for j in range(len(h)):
            d=D[:,0]*n[j,1]-D[:,1]*n[j,0];s=c[j]/np.where(np.abs(d)<1e-9,1e-9,d);r=np.where(s>0,np.minimum(r,s),r)
        R[i]=r
    # cloth falls from the widest place above: only a slow draw-in going down
    F=R.copy()
    for i in range(len(ys)-2,-1,-1):F[i]=np.maximum(F[i],F[i+1]-.0036)
    F=np.maximum(F,0);F=nd.gaussian_filter(F,[2.0,2.5],mode=['nearest','wrap']);F=np.maximum(F,nd.gaussian_filter(R,[1,1],mode=['nearest','wrap'])*.995)
    Q=P.copy();t=np.arctan2(P[:,0],P[:,2]-zc);r=np.hypot(P[:,0],P[:,2]-zc);f=nd.map_coordinates(F,[(P[:,1]-ys[0])/.01,(t+np.pi)/(2*np.pi)*120],order=1,mode='nearest')
    w=np.clip((P[:,1]-y0)/.04,0,1)*np.clip((y1-P[:,1])/.05,0,1)*np.clip((.35-Wa)/.25,0,1);k=1+w*np.clip(np.maximum(f,r)/np.maximum(r,1e-4)-1,0,1.2)
    Q[:,0]*=k;Q[:,2]=(P[:,2]-zc)*k+zc;return Q
