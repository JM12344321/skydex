import numpy as np,glob,sys,desi,time
from li import ew; from scipy.spatial import cKDTree; from concurrent.futures import ThreadPoolExecutor
LI=[int(x) for x in open(sys.argv[1]).read().split()]; tag=sys.argv[2]
K=('tid','gid','sv','pg','hp','rv_vrad','rv_feh','sp_feh','rv_teff','rv_logg','rv_sn_r','rv_sn_b','ebv','warn','spec'); P=[]
for f in sorted(glob.glob('data/desi/p*.npz')):
    z=np.load(f); q=np.isin(z['tid'],LI)|((z['warn']==0)&(z['spec']==0)&(z['rv_sn_b']>30)&(z['rv_teff']>5000)&(z['rv_teff']<6900)&(np.maximum(z['rv_feh'],z['sp_feh'])<-.9)&(abs(z['rv_feh']-z['sp_feh'])<.5)); P.append({k:z[k][q] for k in K})
D={k:np.concatenate([p[k] for p in P]) for k in K}; isL=np.isin(D['tid'],LI); v=D['rv_vrad'].astype(float)
X=np.c_[D['rv_teff']/100,D['rv_logg']/.3,(D['rv_feh']+D['sp_feh'])/2/.12,D['ebv']/.03,np.log(D['rv_sn_r'])/.3].astype(float); good=np.isfinite(X).all(1)
import os
known=set(LI)|({int(t) for t in np.load('data/lith.npz')['tid'][(np.load('data/lith.npz')['m'][:,0,0]>.1)]}); ok=good&~np.isin(D['tid'],list(known))
g=[]; used=set()
for t in LI:
    i=np.flatnonzero(D['tid']==t)[0]; same=ok&((abs(v)>120)==(abs(v[i])>120)); C=np.flatnonzero(same); d,n=cKDTree(X[C]).query(X[i],60); tw=[c for c in C[n] if c not in used][:12]; used|=set(tw); g.append((i,tw))
W={'Na':(5891.58,5897.56),'Ca':(6163.9,6440.9),'Ba':(6498.6,),'e1':(5840.,),'e2':(6050.,),'e3':(6350.,)}
def one(i):
    for k in range(2):
        try:
            A=desi.File(desi.url(int(D['sv'][i]),int(D['pg'][i]),int(D['hp'][i]))); I=np.flatnonzero(A.tid==D['tid'][i])[:1]; f=A.arm('R_FLUX',desi.NR,I)[0].astype(float); iv=A.arm('R_IVAR',desi.NR,I)[0].astype(float); x=desi.WR/(1+v[i]/299792.458); r=[]
            for w in W.values(): m=[ew(x,f,iv,a) for a in w]; r.append(sum(a[0] for a in m))
            q=(x>5870)&(x<5920); return r,np.array([np.interp(np.arange(5872,5918,.8),x,f/np.median(f[q]))])[0]
        except Exception as e: err=e
    return None
A=[i for i,_ in g]+[c for _,t in g for c in t]; t0=time.time()
with ThreadPoolExecutor(10) as p: R=dict(zip(A,p.map(one,A)))
print(len(A),'spectra, failed',sum(x is None for x in R.values()),round(time.time()-t0),'s'); np.savez(f'data/na_{tag}.npz',li=[int(D['tid'][i]) for i,_ in g],s=np.array([R[i][1] if R[i] else np.full(58,np.nan) for i,_ in g]),c=np.array([np.nanmean([R[c][1] for c in t if R[c]],0) for _,t in g]))
rng=np.random.default_rng(0)
for nm,sel in(('FAST (main)',[x for x in g if abs(v[x[0]])>120]),('ALL (side)',g)):
    print(nm,len(sel),'lithium stars')
    for j,l in enumerate(W):
        d=np.array([R[i][0][j]-np.nanmedian([R[c][0][j] for c in t if R[c]]) for i,t in sel if R[i]])*1e3; sp=np.concatenate([[(R[c][0][j]-np.nanmedian([R[e][0][j] for e in t if R[e]]))*1e3 for c in t if R[c]] for _,t in sel]); null=[np.nanmedian(rng.choice(sp,len(d))) for _ in range(4000)]; print(f'  {l}: median difference {np.nanmedian(d):6.1f} mA, twins scatter of such a median {np.nanstd(null):5.1f}, higher than twin median {np.sum(d>0)}/{len(d)}, chance {np.mean(np.array(null)>=np.nanmedian(d)):.3f}')
j=0
for i,t in g: print(D['tid'][i],'v %.0f'%v[i],'Na %.0f twins %.0f +- %.0f mA'%(R[i][0][0]*1e3,np.nanmedian([R[c][0][0] for c in t if R[c]])*1e3,np.nanstd([R[c][0][0] for c in t if R[c]])*1e3) if R[i] else 'failed')
