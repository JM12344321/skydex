"""Shuffled dates, a cruder long orbit in the blind search, the two visits left out, and dates when the lines are far apart"""
import sys,datetime as dt,numpy as np,sep as S,scan as C,fit as F,two as W
from multiprocessing import Pool
T0=S.T.copy(); D0=S.D0.copy(); sg=S.SIG.copy(); span=T0[-1]-T0[0]; f=np.arange(.01,.667,1/(2.5*span))
def one(a):
    k,x,KA,KP=a
    if k:       # the short orbit gets the dates of other visits; the long orbit keeps its own
        g=np.random.default_rng(k).permutation(S.G.max()+1); st=np.array([T0[S.G==v][0] for v in range(S.G.max()+1)]); C.T=np.array([st[g[v]]+T0[i]-st[v] for i,v in enumerate(S.G)])
    else: C.T=T0
    return C.one((x,KA,KP,'all'))[0]
if __name__=='__main__':
    with Pool(9) as p:
        if sys.argv[1]=='shuffle':
            for k,KA,KP in [(0,20.,10.),(0,15.,15.),(1,20.,10.),(2,20.,10.),(3,20.,10.)]:
                u=np.array(p.map(one,[(k,x,KA,KP) for x in f],chunksize=30)); print('shuffle' if k else 'right dates',k or '','long orbit',KA,KP,'best period %.4f, better than the median by %.0f'%(1/f[u.argmin()],np.median(u)-u.min()),flush=True)
    if sys.argv[1]=='rest':
        p=W.p0; M=W.tmpl(W.V0); o=S.csv.DictReader(open('entry/epochs.csv')); skip={r['transit_id']:float(r['obs_time_rv'])-1802.5 for r in o if r['deblended_ccds'] not in('0','0.0','False')}
        src=open('sep.py').read().replace("if r['deblended_ccds'] in('0','0.0','False')","")
        ns={'__name__':'x'}; exec(src.split("L=load()")[0],ns); A=[v for v in ns['load']() if v[1] in skip]
        for v in A:
            d=v[2][S.K]; s=np.median(sg); w=2*S.MW/s**2; t=np.array([v[0]]); q=lambda V:np.sum(w*abs(d-(np.exp(-2j*np.pi*V[None,:]/S.DV*S.K[:,None]/S.N)*M).sum(1))**2); c=[q(S.speeds(np.r_[p[:3],p[3]+x,p[4:]],t)[0]) for x in np.arange(0,1,.02)]
            print('squares by clock offset 0, .04, .08 ...',np.round(c[::2]).astype(int).tolist()); print('left-out visit',v[1],'day %.2f'%v[0],'foretold speeds',np.round(S.speeds(p,t)[0]),'squares left %.0f (456 numbers); other clocks %.0f to %.0f; best clock offset %.2f'%(c[0],min(c[3:-2]),max(c),np.argmin(c)*.02))
        b=np.array([F.orbit(p,idx=np.concatenate([np.where(S.G==x)[0] for x in np.random.default_rng(k).integers(0,26,26)]),nf=8)[1] for k in range(80)])
        t=np.arange(4480,4560,.02); V=S.speeds(p,t); sep=V[:,1]-V[:,2]; gap=np.sort(V,1); gap=np.diff(gap,axis=1).min(1)
        for i in range(1,len(t)-1):
            if abs(sep[i])>abs(sep[i-1]) and abs(sep[i])>=abs(sep[i+1]) and abs(sep[i])>100: print((dt.datetime(2014,12,8,12)+dt.timedelta(days=float(t[i]))).strftime('%Y-%m-%d %H:%M'),'A %+.0f B %+.0f C %+.0f (plus 25)'%tuple(V[i]),'closest pair %.0f'%gap[i])
        n=(4550-1500)/6.105; print('clock error by then %.2f days'%((b[:,2]*n+b[:,3]*6.105).std()))
