"""Full orbit fit, and free speeds for one, two, three and four spectra"""
import sys,numpy as np,sep as S
from scipy.optimize import least_squares
from multiprocessing import Pool
T=S.T; n=len(T); P0=np.array([20,10,6.1048,.1,65,65,*S.GAIA,0,0.]); XS=np.array([1,1,1e-4,.01,1,1,10,20,.03,.05,.02,.02])
def resid(V,idx=None,D=None):
    c,M,R=S.chi(V,idx=idx,D=D,full=True); w=np.sqrt(2*S.MW)[None]/S.SIG[slice(None) if idx is None else idx][:,None]; R=R*w; return np.r_[R.real.ravel(),R.imag.ravel()]
def orbit(p=P0,free=range(12),sky=True,idx=None,D=None,nf=40):
    k=np.array(list(free)); p=np.array(p,float)
    def f(q):
        z=p.copy(); z[k]=q; r=resid(S.speeds(z),idx,D); return np.r_[r,(z[6:10]-S.GAIA)/S.GS] if sky else r
    r=least_squares(f,p[k],x_scale=XS[k],max_nfev=nf); z=p.copy(); z[k]=r.x; J=r.jac; e=np.zeros(12); e[k]=np.sqrt(np.diag(np.linalg.inv(J.T@J))); return 2*r.cost,z,e
def free(V,nf=14,idx=None):
    """every speed of every spectrum free; Gauss-Newton with the spectra solved at each step"""
    V=V.copy(); m=V.shape[1]; w=2*S.MW[None]/S.SIG[:,None]**2; c0=S.chi(V); lam=1e-3
    for it in range(nf*3):
        c,M,R=S.chi(V,full=True); P=np.exp(-2j*np.pi*V[:,:,None]/S.DV*S.K/S.N); G=P*M.T[None]*(-2j*np.pi*S.K/S.DV/S.N)
        H=np.einsum('ik,ijk,ilk->ijl',w,G.conj(),G).real; b=np.einsum('ik,ijk,ik->ij',w,G.conj(),R).real
        H=H+(lam*np.einsum('ijj->ij',H)+1e-2)[:,:,None]*np.eye(m); d=np.clip(np.linalg.solve(H,b[:,:,None])[:,:,0],-12,12); c1=S.chi(V+d)
        if c1<c: V=V+d; lam=max(lam/5,1e-5); 
        else: lam*=8
        if 0<=c-c1<.05 or lam>1e6: break
    return S.chi(V),V
if __name__=='__main__':
    c,p,e=orbit(); print('orbit, flat noise: %.0f'%c,np.round(p,4)); cf,VF=free(S.speeds(p)); print('three free: %.0f'%cf)
    for _ in range(3):      # noise of each Fourier mode from the free fit, smoothed
        _,_,R=S.chi(VF,full=True); v=np.mean(np.abs(R/S.SIG[:,None])**2,0)*n/(n-5.); v=np.convolve(np.pad(v,7,'edge'),np.ones(15)/15,'valid'); S.MW[:]=1/v; cf,VF=free(VF)
        s=np.sqrt(np.mean(np.abs(S.chi(VF,full=True)[2])**2*S.MW,1)*n/(n-5.)); S.setsig(s)
    np.save('d/mw.npy',S.MW); np.save('d/sig.npy',S.SIG); c,p,e=orbit(p); np.savez('d/orb.npz',p=p,e=e); np.save('d/VF.npy',VF)
    print('noise per mode (relative) low to high',np.round(1/np.sqrt(S.MW[::30]),2)); print('numbers',2*S.D0.size,'three free %.0f'%free(VF)[0])
    for a,b,q in zip(S.NM,p,e): print('%-6s %.5f +- %.5f'%(a,b,q))
    print('orbit %.0f'%c); c,q,e=orbit(p,sky=False); print('without Gaia sky orbit: %.0f'%c); [print('  %-6s %.5f +- %.5f'%(a,b,x)) for a,b,x in zip(S.NM,q,e)]
