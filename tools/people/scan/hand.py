# hand.py <Avatar> : finger weights and joints in the game's rest pose -> x/<name>.hand.npz (runs the first half of av.py)
import sys
src=open('av.py').read().split('# --- face shapes')[0]
src=src.replace("    if s=='L':print('finger hinge'","    HM_[s]=(Mh[0],Mh[1],Rh@hd,Rh@pn)\n    if s=='L':print('finger hinge'")
HM_={};exec(src)
IX={n:i for i,n in enumerate(gn)}
J=np.zeros((2,5,4,3));R_=np.zeros((2,5,3));FW=np.zeros((N,30));AX=np.zeros((2,2,3))
for si,s in enumerate('RL'):
    L_,t_,f_,n_=HM_[s];AX[si]=[f_,n_]
    for f in range(5):
        names=[f'{s} Finger{f}',f'{s} Finger{f}1',f'{s} Finger{f}2']
        nub=[k for k in B if k.startswith(f'{s} Finger{f}') and 'Nub' in k]
        for j,nm in enumerate(names):
            J[si,f,j]=L_@B[nm]+t_
            for g,w in enumerate(gn):
                if w==nm or (j==2 and w in nub):FW[:,si*15+f*3+j]+=SRC[:,g]
        v=FW[:,si*15+f*3+2]>.5;P2=Q[v];d=J[si,f,2]-J[si,f,1];d/=np.linalg.norm(d);J[si,f,3]=J[si,f,2]+d*((P2-J[si,f,2])@d).max()
        c=P2[np.argsort(-((P2-J[si,f,2])@d))[:6]].mean(0);J[si,f,3]=J[si,f,2]+(c-J[si,f,2])/np.linalg.norm(c-J[si,f,2])*((P2-J[si,f,2])@d).max()
        for j in range(3):
            a,b=J[si,f,j],J[si,f,j+1];u=(b-a)/np.linalg.norm(b-a);m=FW[:,si*15+f*3+j]>.6
            q=Q[m]-a;q=q-(q@u)[:,None]*u;R_[si,f,j]=np.linalg.norm(q,axis=1).mean() if m.sum()>2 else 0
print('nubs',[k for k in B if 'Nub' in k and 'L F' in k][:6],'HM',J[1].round(3).tolist(),'r',R_[1].round(4).tolist(),'ax',AX.round(3).tolist())
np.savez_compressed(f'x/{name}.hand.npz',FW=FW,J=J,R=R_,AX=AX,WT=WT);print('HOK',name)
