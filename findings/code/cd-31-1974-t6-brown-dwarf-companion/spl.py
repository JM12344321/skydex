import pickle,json,numpy as np; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=pickle.load(open('bd/spectra.pkl','rb')); print(len(R),{k:len({r['name'] for r in R if r['k']==k}) for k in('cand','ucs','dom')})
G=np.arange(12100,18600,60.)
def bn(r):
    s=r['sp']; w,f,m,v,q=(np.array(s[k],float) for k in('wavelength','signal','mask','var','quality')); ok=(v>0)&np.isfinite(f)&(m.astype(int)%2==0)&(q>.3); F=np.full(len(G),np.nan);E=F.copy()
    for i,g in enumerate(G):
        u=ok&(abs(w-g)<30)
        if u.sum()>=2: W=1/v[u]; F[i]=(f[u]*W).sum()/W.sum(); E[i]=W.sum()**-.5
    return F,E
if __name__=='__main__':
    C=[r for r in R if r['k']=='cand']; fig,ax=plt.subplots(6,4,figsize=(26,24)); ax=ax.ravel()
    for a,r in zip(ax,C):
        F,E=bn(r); n=np.nanmedian(F); a.errorbar(G,F/n,E/n,fmt='-',lw=1); a.set_ylim(-.5,3); a.set_title(f"{r['name'][-9:]} {r['t'][:9]} {r['lr']} nd{r['nd']} snr{np.nanmedian(F/E):.1f} d{r['dist']:.2f}",fontsize=13); print(r['name'],r['t'][:12],r['lr'],r['nd'],round(float(np.nanmedian(F/E)),1),np.isfinite(F).sum())
    plt.tight_layout(); plt.savefig('bd/sp.png',dpi=45)
