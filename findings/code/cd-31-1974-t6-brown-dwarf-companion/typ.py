import re,json,numpy as np; from spl import bn,G,R
def num(t):
    m=re.match(r"[dsd/]*([MLTY])(\d+\.?\d*)",t or ''); return 'MLTY'.index(m[1])*10+float(m[2]) if m else None
S={}
for r in R:
    F,E=bn(r)
    if np.isfinite(F).sum()<45 or np.nanmedian(F/E)<5: 
        if r['k']!='cand': continue
    if r['k']=='cand': ty=None
    elif r['k']=='dom': ty=num(r['t']); 
    else:
        o,i,mu=r['t']; ty=num(i) or num(o)
        if ty is None or any(x in str(i)+str(o) for x in('sd','VL','INT','gamma','beta','pec')) or mu not in('N',): continue
    if r['k']=='dom' and ('p' in r['t'] or ':' in r['t'] or 'c' in r['t']): continue
    if r['k']!='cand' and ty is None: continue
    if r['name'] in S and np.isfinite(S[r['name']]['F']).sum()>=np.isfinite(F).sum(): continue
    S[r['name']]=dict(F=F,E=E,t=ty,k=r['k'],lab=str(r['t']),nd=r['nd'])
Tm=[(n,s) for n,s in S.items() if s['k']!='cand']; print('templates',len(Tm),{k:sum(s['k']==k for _,s in Tm) for k in('ucs','dom')}); print('types',sorted(round(s['t'],1) for _,s in Tm))
def fit(s,ex=None):
    o=[]
    for n,q in Tm:
        if n==ex: continue
        u=np.isfinite(s['F'])&np.isfinite(q['F']); 
        if u.sum()<25: continue
        # allow a linear slope (+-) because red-grism flux calibration varies
        y,T=s['F'][u],q['F'][u]; n0=np.median(T); T=T/n0; eT=q['E'][u]/n0; k=(y*T).sum()/(T*T).sum()
        for _ in range(3): W=1/(s['E'][u]**2+(k*eT)**2+(.04*abs(k*T))**2); k=(W*y*T).sum()/(W*T*T).sum()
        o.append(((W*(y-k*T)**2).sum()/u.sum(),q['t'],n))
    o.sort()
    if not o: return None
    b=o[:5]; w=np.array([np.exp(-(x[0]-b[0][0])/max(b[0][0],.3)) for x in b]); t=np.array([x[1] for x in b]); m=(w*t).sum()/w.sum(); return m,np.sqrt((w*(t-m)**2).sum()/w.sum()),b
nm=lambda t:'MLTY'[int(t//10)]+f'{t%10:.1f}'
if __name__=='__main__':
    D=[]
    for n,s in Tm:
        z=fit(s,n)
        if z: D.append((s['t'],z[0],s['k'],n))
    e=np.array([b-a for a,b,*_ in D]); t=np.array([x[0] for x in D]); print('leave-one-out: median',np.median(e).round(2),'rms',e.std().round(2),'68%',np.percentile(abs(e),68).round(2),'95%',np.percentile(abs(e),95).round(2))
    for lo,hi in((5,10),(10,15),(15,20),(20,25),(25,30)):
        u=(t>=lo)&(t<hi); print(lo,hi,u.sum(),'med',np.median(e[u]).round(2) if u.any() else '','68%',np.percentile(abs(e[u]),68).round(2) if u.any() else '')
    res={}
    for n,s in S.items():
        if s['k']=='cand':
            z=fit(s)
            if z: print(n,s['lab'][:12],'SNR',round(float(np.nanmedian(s['F']/s['E'])),0),nm(z[0]),'+-',round(z[1],1),[(round(x[0],2),nm(x[1]),x[2][:22]) for x in z[2]]); res[n]=(float(z[0]),float(z[1]),float(z[2][0][0]))
    json.dump(res,open('bd/types.json','w'))
