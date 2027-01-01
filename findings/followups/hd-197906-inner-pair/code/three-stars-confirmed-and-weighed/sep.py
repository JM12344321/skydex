"""Three spectra taken apart without star templates. For trial speeds, the best three spectra follow from a linear fit, one Fourier mode at a time."""
import csv,glob,numpy as np
C0=299792.458; DV=8.74; N=940; K=np.arange(8,236); T0=1500.
def load(skip=()):
    I={r['transit_id']:r for r in csv.DictReader(open('entry/epochs.csv')) if r['deblended_ccds'] in('0','0.0','False')}; o=[]   # two deblended visits left out, as in the entry
    for f in sorted(glob.glob('d/sp/*.csv')):
        R=list(csv.DictReader(open(f))); tr=R[0]['transit_id']
        if tr not in I or tr in skip: continue
        a=np.array([[float(r[c] or 'nan') for c in ('wavelength','flux','flux_error')] for r in R]); w,y=a[:,0],a[:,1]; ok=np.isfinite(y)
        g=846.6*np.exp(np.arange(N)*DV/C0); miss=1-np.interp(g,w,ok*1.); y=np.interp(g,w[ok],y[ok]); y=y/np.median(y)
        x=np.linspace(-1,1,N); B=np.polynomial.chebyshev.chebvander(x,5); q=np.ones(N,bool)
        for _ in range(6): c=np.linalg.lstsq(B[q],y[q],rcond=None)[0]; r=y-B@c; s=1.4826*np.median(np.abs(r[q])); q=(r>-1.5*s)&(r<4*s)
        y=y/(B@c)-1; t=np.ones(N); n=30; t[:n]=.5-.5*np.cos(np.pi*np.arange(n)/n); t[-n:]=t[:n][::-1]
        F=np.fft.rfft(y*t)/np.sqrt(N); nz=np.sqrt(np.mean(np.abs(F[300:440])**2)); o.append((float(I[tr]['obs_time_rv'])-1802.5,tr,F,nz,(miss>.5).sum(),np.nanmedian(a[:,2])))
    o.sort(key=lambda v:v[0]); return o
L=load(); T=np.array([v[0] for v in L]); TR=[v[1] for v in L]; FF=np.array([v[2] for v in L])
G=np.r_[0,np.cumsum(np.diff(T)>2)]  # visits: runs of transits no more than 2 days apart
_hi=np.array([v[3] for v in L]); D0=FF[:,K]
SIG=np.load('d/sig.npy') if __import__('os').path.exists('d/sig.npy') else _hi.copy()
def setsig(s):
    global SIG; SIG=s
MW=np.load('d/mw.npy') if __import__('os').path.exists('d/mw.npy') else np.ones(len(K))   # noise per Fourier mode, from free fits (noise.py)
def chi(V,D=None,sig=None,idx=None,full=False,ridge=1e-3):
    """V: speeds (visit, star) km/s. Returns the sum of squares left, in noise units"""
    D=D0 if D is None else D; sig=SIG if sig is None else sig; idx=slice(None) if idx is None else idx
    D=D[idx]; W=1/sig[idx]**2; P=np.exp(-2j*np.pi*V[idx][:,:,None]/DV*K/N)   # i,j,k
    M=np.einsum('i,ijk,ilk->kjl',W,P.conj(),P); n=V.shape[1]; M=M+ridge*W.sum()*np.eye(n); b=np.einsum('i,ijk,ik->kj',W,P.conj(),D)
    S=np.linalg.solve(M,b[:,:,None])[:,:,0]
    c=2*np.sum(MW*(np.sum(W[:,None]*np.abs(D)**2,0)-np.sum((b.conj()*S).real,1)))
    if full: R=D-np.einsum('ijk,kj->ik',P,S); return c,S,R
    return c
def outer(t,P,tp,e,w):
    M=2*np.pi*(t-tp)/P; E=M+e*np.sin(M)
    for _ in range(12): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); q=np.sqrt(1-e*e)
    z=P*86400/(2*np.pi)*q*((np.cos(E)-e)*np.sin(w)+q*np.sin(E)*np.cos(w))   # km per km/s of half-swing
    return np.cos(nu+w)+e*np.cos(w),z
NM=['KA','Kpair','Pin','tin','KB','KC','Pout','Tp','e','w','hin','kin']
GAIA=np.array([1231.102,482.805+936.875,.51518,np.radians(34.0417)]); GS=np.array([3.176,5.873,.01897,np.radians(2.093)])
def speeds(p,t=None):
    """A follows -, pair follows +; B and C opposite in the pair; light needs time to cross the long orbit"""
    t=T if t is None else t; KA,KP,Pi,ti,KB,KC,Po,Tp,e,w,h,k=p; o,z=outer(t,Po,Tp,e,w); f=2*np.pi*(t+KP*z/C0/86400-T0-ti*Pi)/Pi
    s=np.sin(f)+h*np.sin(2*f)+k*np.cos(2*f); return np.column_stack([KA*o,-KP*o+KB*s,-KP*o-KC*s])
if __name__=='__main__':
    print(len(T),'spectra',G.max()+1,'visits',round(T[0]),round(T[-1])); print('noise/given error',np.round(np.median([v[3]/v[5] for v in L]),2),'S/N',np.round(1/_hi,0))
    X={r['transit_id']:float(r['obs_time_rv'])-1802.5 for r in csv.DictReader(open('d/dbl.csv'))}; print('largest time difference to the Gaia speed table (days)',max(abs(X[t]-T[i]) for i,t in enumerate(TR) if t in X))
