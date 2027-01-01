"""Made-up spectra: (1) three stars with known speeds, are they found back? (2) only two stars that move freely, does the three-star orbit ever win?"""
import numpy as np,sep as S,fit as F,two as W
from multiprocessing import Pool
p0=W.p0; M3=W.tmpl(W.V0); V2=np.load('d/V2.npy'); M2=W.tmpl(V2); n=len(S.T)
def fake(M,V,r):
    Y=(np.exp(-2j*np.pi*V[:,:,None]/S.DV*S.K/S.N)*M.T[None]).sum(1); s=S.SIG[:,None]/np.sqrt(S.MW)[None]/np.sqrt(2); return Y+s*(r.normal(size=Y.shape)+1j*r.normal(size=Y.shape))
def three(k):
    r=np.random.default_rng(k); q=p0.copy(); q[[0,1,4,5]]*=r.uniform(.85,1.15,4); q[3]+=r.uniform(-.05,.05); D=fake(M3,S.speeds(q),r); c,x,e=F.orbit(p0,D=D,nf=15); return np.r_[x[[0,1,4,5]]-q[[0,1,4,5]],e[[0,1,4,5]]]
def null(k):
    r=np.random.default_rng(k); S.D0[:]=fake(M2,V2,r); c2=F.free(V2)[0]; c3=min(F.orbit(np.r_[p0[:3],d,p0[4:]],nf=8)[0] for d in (.084,.584,.334,.834)); return c3-c2
def real(k):
    r=np.random.default_rng(k); S.D0[:]=fake(M3,W.V0,r); c2=min(F.free(W.start(j))[0] for j in (0,3,4)); return F.orbit(p0,nf=8)[0]-c2
if __name__=='__main__':
    with Pool(9) as p:
        a=np.array(p.map(three,range(60),chunksize=2)); 
        for i,k in enumerate(('KA','Kpair','KB','KC')): print('planted %-5s found minus put in %.3f +- %.3f (quoted error %.3f)'%(k,a[:,i].mean(),a[:,i].std(),np.median(a[:,4+i])))
        b=np.array(p.map(null,range(40),chunksize=1)); print('made from two free stars: orbit minus free two: %.0f to %.0f'%(b.min(),b.max())); b=np.array(p.map(real,range(100,140),chunksize=1)); print('made from three stars: %.0f to %.0f'%(b.min(),b.max()))
