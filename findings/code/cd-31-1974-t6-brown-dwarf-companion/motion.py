"""motion of the T dwarf near CD-31 1974 with parallax, every dated detection, against the long-term motion of the binary"""
import sys,csv,io,numpy as np,json; sys.path[:0]=['wdl']; A=sys.argv; sys.argv=['x','1','1']
from nsc import tap
from astropy.time import Time; from astropy.coordinates import get_body_barycentric
ra,dec=70.05432176972904,-31.023962657946456; plx=32.47; c=np.cos(np.radians(dec)); a,d=np.radians(ra),np.radians(dec)
def pf(t):
    e=get_body_barycentric('earth',Time(t,format='jyear',scale='tdb')).xyz.to('au').value; return np.array([e[0]*np.sin(a)-e[1]*np.cos(a),e[0]*np.cos(a)*np.sin(d)+e[1]*np.sin(a)*np.sin(d)-e[2]*np.cos(d)])
E=[]; s=tap(f"select ra,dec,raerr,decerr,mjd,filter,mag_auto from nsc_dr2.meas where ra>{ra-.0009} and ra<{ra+.0009} and dec>{dec-.0009} and dec<{dec+.0009}")
if s.startswith('ERR'): print('meas',s[:80]); E.append((2015.77,-251.,-1470.,39,'NSC mean'))
else:
    L=list(csv.DictReader(io.StringIO(s))); print(len(L),'DECam detections')
    for x in L: E.append((2000+(float(x['mjd'])-51544.5)/365.25,(float(x['ra'])-ra)*c*3.6e6,(float(x['dec'])-dec)*3.6e6,np.hypot(25,1e3*float(x['raerr'])),'DECam '+x['filter']+' '+x['mag_auto'][:5]))
E+=[(2014.97,-248.,-1573.,60,'VISTA'),(2024.663,0.,0.,40,'Euclid')]
T=np.array([e[0] for e in E])-2017.5; s=np.array([e[3] for e in E]); F=np.array([pf(e[0]) for e in E]); X=np.array([e[1] for e in E])-plx*F[:,0]; Y=np.array([e[2] for e in E])-plx*F[:,1]
M=np.c_[np.ones(len(T)),T]/s[:,None]; C=np.linalg.inv(M.T@M); x=C@M.T@(X/s); y=C@M.T@(Y/s); se=C[1,1]**.5; print('dwarf pm',x[1].round(1),y[1].round(1),'+-',se.round(1),'chi2',(((X-x[0]-x[1]*T)/s)**2).sum().round(1),(((Y-y[0]-y[1]*T)/s)**2).sum().round(1),'n',len(T))
for e in E: print(round(e[0],2),e[4],round(e[1]),round(e[2]),round(e[3]))
h=np.array([(70.0054771-70.00533570)*np.cos(np.radians(31.0746))*3.6e6,(-31.0745605+31.07571955)*3.6e6])/26.25; print('binary, Hipparcos 1991.25 to Gaia 2017.5',h.round(1),'difference',(np.array([x[1],y[1]])-h).round(1),'sigma',np.hypot(*(np.array([x[1],y[1]])-h)).round(1)/se.round(1))
json.dump(dict(E=[[float(v) if not isinstance(v,str) else v for v in e] for e in E],pm=[float(x[1]),float(y[1]),float(se)],star=h.tolist(),x0=[float(x[0]),float(y[0])],F=F.tolist()),open('bd2/hds.json','w'))
