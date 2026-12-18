"""E460/r465: do void/wall clock-rate differences (timescape, written in the medium's lapse language)
fit Pantheon+ as well as LCDM?  Full STAT+SYS covariance, z>0.023 Hubble flow, calibrators excluded.
Shape test only: absolute offset M (and so H0) is marginalised analytically."""
import numpy as np, sys
from scipy.integrate import cumulative_trapezoid, quad
from scipy.optimize import minimize_scalar, minimize
D='/home/user/w/pp/'
import io
rows=[l.split() for l in open(D+'Pantheon+SH0ES.dat')]
h=rows[0]; ix={k:i for i,k in enumerate(h)}
dat=np.array([[float(r[ix[k]]) for k in ['zHD','zHEL','m_b_corr','IS_CALIBRATOR']] for r in rows[1:]])
N=len(dat)
raw=np.loadtxt(D+'Pantheon+SH0ES_STAT+SYS.cov'); n=int(raw[0]); C=raw[1:].reshape(n,n)
sel=(dat[:,0]>0.023)&(dat[:,3]==0)
z=dat[sel,0]; zh=dat[sel,1]; m=dat[sel,2]; Cs=C[np.ix_(sel,sel)]
Ci=np.linalg.inv(Cs); one=np.ones(len(z))
print('N SN used',len(z), 'z range',z.min(),z.max())
def chi2_from_mu(mu_shape):  # mu_shape = 5log10(dL dimless); marginalise offset
    r=m-mu_shape
    A=one@Ci@one; B=one@Ci@r
    return r@Ci@r - B*B/A, B/A
zg=np.linspace(0,2.4,4001)
def lcdm(Om):
    E=np.sqrt(Om*(1+zg)**3+1-Om); Dc=cumulative_trapezoid(1/E,zg,initial=0)
    D=np.interp(z,zg,Dc); return 5*np.log10((1+zh)*D)
def ts(fv0,variant=0):
    c=(1-fv0)/fv0
    tau=np.linspace(1e-4,1,200001)
    a=(tau**2*(tau+c)/(1+c))**(1/3)       # abar/abar0
    fv=tau/(tau+c); g=(2+fv)/2; g0=(2+fv0)/2*0+ (2+1/(1+c))/2
    one_z=(1/a)*(g/g0)
    # comoving distance integral int dtau/a from tau to 1
    I=cumulative_trapezoid(1/a,tau,initial=0); Dtot=I[-1]-I
    zz=one_z-1
    o=np.argsort(zz); zz=zz[o]; Dtot=Dtot[o]; aa=a[o]; gg=(g/g0)[o]
    D=np.interp(z,zz,Dtot); aE=np.interp(z,zz,aa); gE=np.interp(z,zz,gg)
    zt=1+np.interp(z,zz,zz)
    if variant==0: dA=aE*D; dL=(1+z)**2*dA   # standard flux dilation in observed z
    if variant==1: dL=(1+z)*D                # plain: ignore lapse in distance
    if variant==2: dL=(1+z)*D*gE             # Wiltshire-like lapse factor
    return 5*np.log10(np.maximum(dL,1e-12)*(1+zh)/(1+z)) 
res={}
# LCDM
f=lambda Om: chi2_from_mu(lcdm(Om))[0]
o=minimize_scalar(f,bounds=(0.05,0.9),method='bounded'); res['LCDM']=(o.x,o.fun)
print('LCDM Om=%.3f chi2=%.2f'%o.x,o.fun) if False else print('LCDM Om=%.4f chi2=%.2f'%(o.x,o.fun))
# EdS and Milne (no-acceleration references)
print('EdS chi2 %.1f'%chi2_from_mu(lcdm(1.0-1e-9))[0])
E=lambda zz_:1.0
Dm=np.log(1+zg); print('Milne chi2 %.1f'%chi2_from_mu(5*np.log10((1+zh)*np.interp(z,zg,Dm)))[0])
for var in (0,1,2):
    g=lambda fv0: chi2_from_mu(ts(fv0,var))[0]
    grid=np.linspace(0.40,0.95,56); vals=[g(x) for x in grid]
    i=int(np.argmin(vals)); o=minimize_scalar(g,bounds=(grid[max(i-1,0)],grid[min(i+1,55)]),method='bounded')
    print('timescape variant',var,'fv0=%.3f OmegaM_bare=%.3f chi2=%.2f dchi2 vs LCDM=%.2f'%(o.x,0.5*(1-o.x)*(2+o.x),o.fun,o.fun-res['LCDM'][1]))
    res['TS%d'%var]=(o.x,o.fun)
# LCDM with the same 1 parameter has 1 shape param -> same dof; also plot-friendly residual summary
np.save('/home/user/w/out/r465_res.npy',res,allow_pickle=True)
