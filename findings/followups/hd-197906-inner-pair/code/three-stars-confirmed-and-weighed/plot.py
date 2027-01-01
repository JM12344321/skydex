import numpy as np
for w in ('early','late'):
    a=np.load('d/scan_%s.npy'%w); P=1/a[:,0]; y=np.median(a[:,1])-a[:,1]; e=np.geomspace(2,12,321); o=open('p_%s.csv'%w,'w'); o.write('period,better\n')
    for i in range(320):
        m=(P>=e[i])&(P<e[i+1])
        if m.any(): j=np.where(m)[0][y[m].argmax()]; o.write('%.4f,%.0f\n'%(P[j],max(y[j],0)))
