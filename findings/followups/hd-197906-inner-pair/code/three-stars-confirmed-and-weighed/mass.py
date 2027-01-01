"""Masses of the three stars: speeds from the spectra, tilt of the long orbit from Gaia's sky positions. Ranges: visits drawn at random with repeats."""
import csv,numpy as np,sep as S,fit as F
from multiprocessing import Pool
p0=np.load('d/orb.npz')['p']; GM=1.0361e-7
def masses(p,inc=121.735,plx=3.264,a0=1.3916):
    KA,KP,Pi,_,KB,KC,Po,_,e,w,h,k=p; si=np.sin(np.radians(inc)); f=GM*Po*(1-e*e)**1.5*(KA+KP)**2/si**3; A,BC=f*KP,f*KA
    m=GM*Pi*(KB+KC)**2; B,C=m*KC,m*KB; i2=np.degrees(np.arcsin(min(1,((B+C)/BC)**(1/3)))); rel=(Po/365.25)**2*(A+BC); rel=rel**(1/3); off=a0/plx/rel
    return dict(A=A,pair=BC,B=BC*KC/(KB+KC),C=BC*KB/(KB+KC),total=A+BC,tilt_in=i2,BC_min=B+C,ratio_CB=KB/KC,ratio_Apair=KP/KA,share_A=A/(A+BC)+off,share_A_low=A/(A+BC)-off,a_rel_AU=rel,KA=KA,Kpair=KP,KB=KB,KC=KC,Pin=Pi,Pout=Po,e=e,hin=h,kin=k)
def visits(r):
    v=r.integers(0,S.G.max()+1,S.G.max()+1); return np.concatenate([np.where(S.G==x)[0] for x in v])
def boot(k):
    r=np.random.default_rng(k); q=F.orbit(p0,idx=visits(r),nf=10)[1]; return masses(q,121.735+r.normal()*.844,3.264+r.normal()*.0133,1.3916+r.normal()*.0162)
def bootns(k): r=np.random.default_rng(k); q=F.orbit(p0,idx=visits(r),nf=10,sky=False)[1]; return masses(q,121.735+r.normal()*.844)
def strength(M):
    """line strength of B and C against A: same pattern, scaled and smeared"""
    from scipy.optimize import least_squares
    o=[]
    for j in (1,2):
        f=lambda q:(lambda d:np.r_[d.real,d.imag])((M[:,j]*np.exp(-2j*np.pi*S.K*q[2]/S.DV/S.N)-q[0]*M[:,0]*np.exp(-q[1]*(S.K/100.)**2))*np.sqrt(S.MW))
        r=min((least_squares(f,[.6,.1,s]) for s in (-10,0,10)),key=lambda r:r.cost); o+=[r.x[0],1-2*r.cost/np.sum(S.MW*abs(M[:,j])**2)]
    return o
def sboot(k): r=np.random.default_rng(k); i=visits(r); a,_,c,_=strength(S.chi(S.speeds(p0),idx=i,full=True)[1]); return 1/(1+a+c),a/(1+a+c),c/(1+a+c)
if __name__=='__main__':
    m=masses(p0); print({k:round(float(v),4) for k,v in m.items()})
    with Pool(9) as p: B=p.map(boot,range(300),chunksize=4); N=p.map(bootns,range(150),chunksize=4); s=np.array(p.map(sboot,range(200),chunksize=4))
    for nm,X in (('with the sky orbit',B),('spectra alone (tilt still from the sky)',N)):
        print(nm)
        for k in m: v=np.array([x[k] for x in X]); print('  %-12s %.4f  68%%: %.4f to %.4f   95%%: %.4f to %.4f'%(k,np.median(v),*np.percentile(v,[16,84,2.5,97.5])))
    np.save('d/mboot.npy',np.array([[x[k] for k in ('A','B','C')] for x in B]))
    M=S.chi(S.speeds(p0),full=True)[1]; o=strength(M); print('line strength against A: B %.3f (pattern match %.3f), C %.3f (%.3f)'%tuple(o)); print('light shares from line strength A B C',[('%.3f +- %.3f'%(a,b)) for a,b in zip(np.median(s,0),s.std(0))])
    Q=[l.split() for l in open('d/eem.txt')]; h=next(i for i,l in enumerate(Q) if l and l[0]=='#SpT'); H=Q[h]; T=[]
    for l in Q[h+1:]:
        if len(l)<len(H) or l[0][:1] not in 'AFGK' or not l[0].endswith('V'): continue
        try: T.append([float(l[H.index(k)]) for k in ('Msun','Teff','R_Rsun','M_G','Bp-Rp')])
        except ValueError: pass
    T=np.array(sorted(T)); MG=9.702-5*np.log10(100/3.264); L=10**(-.4*np.interp([m['A'],m['B'],m['C']],T[:,0],T[:,3])); print('brightness: seen M_G %.2f (no dust) ; three dwarfs of these masses %.2f, shares'%(MG,-2.5*np.log10(L.sum())),np.round(L/L.sum(),3),'colours',np.round(np.interp([m['A'],m['B'],m['C']],T[:,0],T[:,4]),2),'seen .78')
