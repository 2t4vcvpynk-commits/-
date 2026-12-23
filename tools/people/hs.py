# every hair style on the reference skull -> hs_<style>.npz (rig space)
import sys;from hair import *;from heads import *
def skull():
    h=Head(REF);return Skull(h.P,h.N,h.E),h
if __name__=='__main__':
    Image.fromarray(strands()).save('strand.png');sk,h=skull()
    for st in sys.argv[1:] or('short','side','messy','slick','long','bun','pony','bangs','bald'):
        p,n,u,k,T=cards(make(sk,st),sk.E);np.savez(f'hs_{st}.npz',P=h2r(p,sk.E),N=n,U=u,K=k,T=T);print(st,len(T),flush=True)
