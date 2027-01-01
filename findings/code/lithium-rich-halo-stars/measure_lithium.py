# Lithium line strength at 6709.7 A (vacuum) and eight fake places; same recipe as lith.py of 26 Dec. Needs rows with sv,pg,hp,tid,vrad.
import numpy as np,desi,sys,os,time
from concurrent.futures import ThreadPoolExecutor
from scipy.optimize import curve_fit
W0=6709.7; FK=[6640.,6652.,6664.,6688.,6697.,6724.,6736.,6748.]
def ew(x,f,iv,w):
    q=(abs(x-w)<1.5)&(iv>0); s=(abs(x-w)>3)&(abs(x-w)<11)&(iv>0)
    if q.sum()<3 or s.sum()<12: return np.nan,np.nan
    for _ in range(2):
        p=np.polyfit(x[s]-w,f[s],1,w=np.sqrt(iv[s])); rs=(f-np.polyval(p,x-w))*np.sqrt(iv); s&=abs(rs)<3.5
    c=np.polyval(p,x-w); dx=x[1]-x[0]; return ((1-f[q]/c[q])*dx).sum(),dx/np.median(c[q])*np.sqrt((1/iv[q]).sum()+q.sum()**2/iv[s].sum())
def shape(x,f,v,w=W0):
    G=lambda x,a,c,d,b,g:b*(1+g*(x-w)/20)*(1-a*np.exp(-.5*((x-c)/d)**2))
    k=(v>0)&(abs(x-w)<10); v=np.where(v>0,1/(1/np.where(v>0,v,1)+(.01*np.median(f[k]))**2),0)
    try: o,_=curve_fit(G,x[k],f[k],[.2,w,.7,np.median(f[k]),0],1/np.sqrt(v[k]),maxfev=3000)
    except Exception: return np.nan,np.nan,np.nan,np.nan
    return o[0],o[1]-w,2.355*abs(o[2]),np.sqrt(np.mean((f[k]-G(x[k],*o))**2*v[k]))
def one(kv):
    (sv,pg,hp),rows=kv
    try:
        A=desi.File(desi.url(int(sv),int(pg),int(hp))); pos={t:i for i,t in enumerate(A.tid.tolist())}
        rows=sorted(rows,key=lambda r:pos[r[0]]); I=np.array([pos[r[0]] for r in rows]); f=A.arm('R_FLUX',desi.NR,I,3).astype(float); v=A.arm('R_IVAR',desi.NR,I,3).astype(float); out=[]
        for a,(tid,rv) in enumerate(rows):
            x=desi.WR/(1+rv/299792.458); i=np.searchsorted(x,6630); out.append((tid,np.array([ew(x,f[a],v[a],w) for w in [W0]+FK]),np.array([x[i:i+170],f[a][i:i+170],v[a][i:i+170]])))
        return out
    except Exception as e: return repr(e)[:120]
def measure(S,idx,threads=8,limit=None):
    F={}; [F.setdefault((int(S['sv'][i]),int(S['pg'][i]),int(S['hp'][i])),[]).append((int(S['tid'][i]),float(S['rv_vrad'][i]))) for i in idx]
    T=[];M=[];P=[];bad=[];t=time.time()
    with ThreadPoolExecutor(threads) as p:
        for r in p.map(one,F.items()):
            if isinstance(r,str): bad.append(r); continue
            for a,m,q in r: T.append(a);M.append(m);P.append(q)
    print(len(T),'spectra',len(F),'files',len(bad),'bad',round(time.time()-t),'s',bad[:2],flush=True); return np.array(T,'i8'),np.array(M),np.array(P)
