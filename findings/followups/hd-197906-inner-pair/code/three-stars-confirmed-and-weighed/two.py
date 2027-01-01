"""Can two spectra that move as they like do as well as three on the orbit? Also: visits held out, wrong clocks, made-up spectra."""
import sys,csv,numpy as np,sep as S,fit as F
from multiprocessing import Pool
T=S.T; n=len(T); z=np.load('d/orb.npz'); p0=z['p']; V0=S.speeds(p0); g=np.arange(-120,121,6.)
def tmpl(V,idx=None): return S.chi(V,full=True,idx=idx)[1]
def best2(M,i,D=None):
    """given two spectra, the best pair of speeds of spectrum i on a grid, then refined"""
    d=(S.D0 if D is None else D)[i]; w=2*S.MW/S.SIG[i]**2; E=np.exp(-2j*np.pi*g[:,None]/S.DV*S.K/S.N); a=E*M[:,0]; b=E*M[:,1]
    ca=((w*(a.conj()*d)).real).sum(1); cb=((w*(b.conj()*d)).real).sum(1); ab=((w*a.conj())@b.T).real; aa=(w*abs(a)**2).sum(1); bb=(w*abs(b)**2).sum(1)
    X=aa[:,None]+bb[None]+2*ab-2*ca[:,None]-2*cb[None]; j,k=np.unravel_index(X.argmin(),X.shape); return g[j],g[k]
def polish(M,i,v,D=None):
    from scipy.optimize import minimize
    d=(S.D0 if D is None else D)[i]; w=2*S.MW/S.SIG[i]**2; f=lambda v:np.sum(w*np.abs(d-(np.exp(-2j*np.pi*np.array(v)[None,:]/S.DV*S.K[:,None]/S.N)*M).sum(1))**2)
    r=minimize(f,v,method='Nelder-Mead',options=dict(initial_simplex=np.vstack([v]+[np.array(v)+4*np.eye(len(v))[q] for q in range(len(v))]),xatol=.05,fatol=.05)); return r.fun,r.x
def two(V,rounds=5):
    c,V=F.free(V)
    for _ in range(rounds):
        M=tmpl(V); U=np.array([best2(M,i) for i in range(n)]); c1,U=F.free(U)
        if c1>c-.5: break
        c,V=c1,U
    return c,V
def start(k):
    r=np.random.default_rng(k)
    if k==0: return V0[:,[0,1]]
    if k==1: return V0[:,[0,2]]
    if k==2: return V0[:,[1,2]]
    if k==3:
        X={q['transit_id']:(float(q['radial_velocity_primary'])-25,float(q['radial_velocity_secondary'])-25) for q in csv.DictReader(open('d/dbl.csv'))}; return np.array([X.get(t,tuple(V0[i,:2])) for i,t in enumerate(S.TR)])
    if k==4: return np.column_stack([V0[:,0],np.where(abs(V0[:,1]-V0[:,0])>abs(V0[:,2]-V0[:,0]),V0[:,1],V0[:,2])])
    if k==5: return np.sort(V0,1)[:,[0,2]]
    if k==6: return np.sort(V0,1)[:,[1,2]]
    if k==7: return np.sort(V0,1)[:,[0,1]]
    if k%2: return np.column_stack([V0[i,r.permutation(3)[:2]][None] if 0 else V0[i,r.permutation(3)[:2]] for i in range(n)]).T
    return r.uniform(-90,90,(n,2))
def job2(k): return k,*two(start(k))
def hold(a):
    """leave one visit out: three spectra learned elsewhere at speeds foretold by an orbit fitted without that visit; two spectra learned elsewhere but free to move to the best place"""
    v,V2=a; out=np.where(S.G==v)[0]; inn=np.where(S.G!=v)[0]; c,q,_=F.orbit(p0,idx=inn,nf=8); M=tmpl(S.speeds(q),inn); M2=tmpl(V2,inn); a=b=m=0
    for i in out:
        w=2*S.MW/S.SIG[i]**2; f=lambda vv,MM:np.sum(w*np.abs(S.D0[i]-(np.exp(-2j*np.pi*np.array(vv)[None,:]/S.DV*S.K[:,None]/S.N)*MM).sum(1))**2)
        a+=f(S.speeds(q)[i],M); s=[polish(M2,i,np.array(x)) for x in (best2(M2,i),V2[i])]; b+=min(x[0] for x in s)
    return v,len(out),a,b
def clock(d): q=p0.copy(); q[3]+=d; c,x,_=F.orbit(q,free=[0,1,4,5,6,7,8,9],nf=10); return d,c
def nostar(a):
    nm,f=a; return nm,S.chi(f(V0))
if __name__=='__main__':
    c3=S.chi(V0); cf,_=F.free(V0); print('data points %d. three spectra on the orbit: %.0f; three with free speeds: %.0f'%(2*S.D0.size,c3,cf))
    for nm,c in [('no star B',[0,2]),('no star C',[0,1]),('no star A',[1,2]),('A only',[0])]: print('orbit, %-10s %.0f'%(nm,S.chi(V0[:,c])))
    V=V0.copy(); V[:,2]=0; print('orbit A and B, C standing still %.0f'%S.chi(V)); print('orbit plus a fourth spectrum standing still %.0f'%S.chi(np.c_[V0,np.zeros(n)]))
    with Pool(9) as p:
        R=p.map(job2,range(44),chunksize=1); print('two spectra, free speeds, 44 starts:',np.round(sorted(r[1] for r in R)[:12])); print('named starts',[round(r[1]) for r in R[:8]]); b=min(R,key=lambda r:r[1]); np.save('d/V2.npy',b[2])
        H=np.array(p.map(hold,[(v,b[2]) for v in range(S.G.max()+1)],chunksize=1)); np.save('d/hold.npy',H); print('held out: three foretold %.0f, two free to move %.0f; three better in %d of %d visits'%(H[:,2].sum(),H[:,3].sum(),(H[:,2]<H[:,3]).sum(),len(H))); print(np.round(H).astype(int).tolist())
        C=p.map(clock,np.arange(0,1,.04),chunksize=1); print('moved clocks',[(round(d,2),round(c)) for d,c in C])
