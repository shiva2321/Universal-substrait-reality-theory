import numpy as np, importlib.util, sys
src=open('r465_timescape_sn.py').read().split("res={}")[0]
exec(src)
from scipy.optimize import minimize_scalar
def ts2(fv0,s,k):
    c=(1-fv0)/fv0; tau=np.linspace(1e-4,1,100001)
    a=(tau**2*(tau+c)/(1+c))**(1/3); fv=tau/(tau+c); g=(2+fv)/2; g0=(2+1/(1+c))/2
    onez=(1/a)*(g/g0)**s
    I=cumulative_trapezoid(1/a,tau,initial=0); Dt=I[-1]-I
    zz=onez-1; o=np.argsort(zz)
    D=np.interp(z,zz[o],Dt[o]); aE=np.interp(z,zz[o],a[o])
    # k=1: dL=(1+z)^2 aE D ; k=0: dL=(1+z) D (Milne-like comoving)
    dL=(1+z)**2*aE*D if k==1 else (1+z)*D
    return 5*np.log10(dL*(1+zh)/(1+z))
for k in (1,0):
  for s in (-1,-0.5,0,0.5,1,2):
    g=lambda f: chi2_from_mu(ts2(f,s,k))[0]
    grid=np.linspace(0.3,0.97,34); v=[g(x) for x in grid]; i=int(np.argmin(v))
    o=minimize_scalar(g,bounds=(grid[max(i-1,0)],grid[min(i+1,33)]),method='bounded')
    print('k',k,'lapse exponent s',s,'fv0 %.3f chi2 %.1f  d vs LCDM %.1f'%(o.x,o.fun,o.fun-1209.70))
