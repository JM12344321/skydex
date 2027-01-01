import sys,json,csv,pickle,numpy as np; sys.path.insert(0,'bd'); import typ,importlib.util
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
o=sys.argv[1]; J=json.load(open('bd2/hds.json')); B='#0b1020'; E=J['E']; F=np.array(J['F']); plx=32.47; x0,y0=J['x0']; pm=J['star']; R=[]
fig,ax=plt.subplots(1,2,figsize=(15,6),facecolor=B)
for a in ax: a.set_facecolor(B); a.tick_params(colors='#cbd5e1'); [q.set_color('#475569') for q in a.spines.values()]
T=np.array([e[0] for e in E]); X=(np.array([e[1] for e in E])-plx*F[:,0])/1e3; Y=(np.array([e[2] for e in E])-plx*F[:,1])/1e3; S=np.array([e[3] for e in E])/1e3; W=1/S**2; t=np.array([2013.5,2025.2]); a=ax[0]
for l,V,k,col in(('east',X,0,'#f59e0b'),('north',Y,1,'#38bdf8')):
    z=(W*(V-pm[k]*(T-2024.663)/1e3)).sum()/W.sum(); a.plot(t,pm[k]*(t-2024.663)/1e3,color=col,lw=1.6,label=f'binary star, {l}'); a.errorbar(T,V-z,S,fmt='o',color=col,mec='white',ms=6)
    for e,v,s in zip(E,V-z,S): R.append(dict(direction=l,year=round(e[0],3),survey=e[4].split()[0],measured_shift_arcsec=round(float(v),3),error_arcsec=round(float(s),3),star_shift_arcsec=round(pm[k]*(e[0]-2024.663)/1e3,3)))
a.axhline(0,color='#64748b',ls=':'); a.set_title('Dots: the brown dwarf. Lines: its star.',color='white'); a.set_ylabel('shift since the Euclid image (arcsec)',color='#cbd5e1'); a.legend(facecolor=B,labelcolor='white')
q=[r for r in json.load(open('bd2/deep.json')) if r['s']=='4877843702949070336'][0]; b=[typ.bn(r) for r in pickle.load(open('bd2/spectra.pkl','rb')) if r['name']==q['oid']]; f,s=max(b,key=lambda v:np.isfinite(v[0]).sum()); z=typ.fit(dict(F=f,E=s)); print(typ.nm(z[0]),z[1],[(round(x[0],2),typ.nm(x[1]),x[2]) for x in z[2]])
k=typ.S[z[2][0][2]]; u=np.isfinite(f)&np.isfinite(k['F']); w=(f[u]*k['F'][u]/s[u]**2).sum()/(k['F'][u]**2/s[u]**2).sum(); m=np.nanpercentile(f,95); a=ax[1]
a.plot(typ.G/1e4,w*k['F']/m,color='#f59e0b',lw=1.7,label=f"known {typ.nm(z[2][0][1]).replace('.0','')} dwarf, {z[2][0][2]}"); a.errorbar(typ.G/1e4,f/m,s/m,color='white',lw=1,elinewidth=.6,label='the brown dwarf'); a.axvspan(1.33,1.5,color='#1e3a5f',alpha=.5,lw=0); a.axvspan(1.6,1.8,color='#3b2f5f',alpha=.5,lw=0); a.text(1.415,2.6,'water',color='#93c5fd',ha='center'); a.text(1.7,2.6,'methane',color='#c4b5fd',ha='center'); a.set_ylim(-.2,2.9); a.set_xlabel('wavelength (micrometres)',color='#cbd5e1'); a.set_title('Euclid spectrum',color='white'); a.legend(facecolor=B,labelcolor='white',loc='upper center',bbox_to_anchor=(.66,.8),fontsize=9)
plt.tight_layout(); plt.savefig('bd2/hds.png',dpi=90,facecolor=B)
for n,L in(('positions.csv',R),('spectrum.csv',[dict(wavelength_micron=round(g/1e4,4),flux=float(f'{p:.4g}'),error=float(f'{v:.3g}')) for g,p,v in zip(typ.G,f,s) if p==p])):
    w=csv.DictWriter(open(f'{o}/{n}','w'),L[0].keys()); w.writeheader(); w.writerows(L)
