"""Blind search for the short period: the long orbit comes from Gaia's sky positions, the short orbit is tried at every period from 1.5 to 100 days"""
import sys,numpy as np,sep as S
from multiprocessing import Pool
T=S.T; o,z=S.outer(T,*S.GAIA); idx=None
def one(a):
    f,KA,KP,which=a; i={'all':slice(None),'early':T<T[0]+1254,'late':T>=T[0]+1254,'odd':S.G%2==1,'even':S.G%2==0}[which] if which!='all' else None; b=(9e9,0,0)
    for k in (35,65,95):
        for ph in np.arange(0,.5,.1):
            s=np.sin(2*np.pi*((T+KP*z/S.C0/86400-S.T0)*f-ph)); c=S.chi(np.column_stack([KA*o,-KP*o+k*s,-KP*o-k*s]),idx=i)
            if c<b[0]: b=(c,k,ph)
    return b
if __name__=='__main__':
    w=sys.argv[1]; span=T[-1]-T[0]; F=np.arange(.01,.667,1/(4*span)); n=len(F)
    with Pool(9) as p: R=np.array(p.map(one,[(f,20.,10.,w) for f in F],chunksize=40))
    np.save('d/scan_%s.npy'%w,np.c_[F,R]); u=R[:,0]; print(w,n,'periods; median',round(np.median(u),1)); g=u.copy(); k=0
    while k<8: j=g.argmin(); print('P %.5f d  better than the median by %.0f  K %.0f phase %.1f'%(1/F[j],np.median(u)-g[j],*R[j,1:])); g[abs(F-F[j])<.0012]=9e9; k+=1
