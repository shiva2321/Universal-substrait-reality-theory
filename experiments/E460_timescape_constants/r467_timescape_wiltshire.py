"""Timescape luminosity distance as in Smale&Wiltshire 2011 (arXiv:1009.5855 eq.14): 
dL=(1+z)^2 t^(2/3) int_t^t0 2dt'/((2+fv)t'^(2/3)), fv=3fv0 H t/(3 fv0 H t+(1-fv0)(2+fv0)) tracker.
1+z options: (a) abar0/abar with abar^3 ~ t^2(t+c) (b) times lapse ratio."""
import numpy as np
exec(open('r465_timescape_sn.py').read().split("res={}")[0])
from scipy.optimize import minimize_scalar
def ts3(f0,opt):
    c=(1-f0)/f0; tau=np.linspace(1e-5,1,200001)
    fv=tau/(tau+c); a=(tau**2*(tau+c)/(1+c))**(1/3)
    g=(2+fv)/2; g0=(2+f0)/2
    onez=1/a*(1 if opt==0 else g/g0)
    integrand=2/((2+fv)*tau**(2/3)); I=cumulative_trapezoid(integrand,tau,initial=0); F=I[-1]-I
    zz=onez-1; o=np.argsort(zz)
    T=np.interp(z,zz[o],tau[o]); Fz=np.interp(z,zz[o],F[o])
    dL=(1+z)**2*T**(2/3)*Fz
    return 5*np.log10(dL*(1+zh)/(1+z))
best={}
for opt in (0,1):
    g=lambda f: chi2_from_mu(ts3(f,opt))[0]
    grid=np.linspace(0.3,0.97,34); v=[g(x) for x in grid]; i=int(np.argmin(v))
    o=minimize_scalar(g,bounds=(grid[max(i-1,0)],grid[min(i+1,33)]),method='bounded')
    print('opt',opt,'fv0 %.3f Om %.3f chi2 %.1f  d vs LCDM %.1f'%(o.x,0.5*(1-o.x)*(2+o.x),o.fun,o.fun-1209.70))
