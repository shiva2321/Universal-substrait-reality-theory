# E500/r505: does a grain medium force vacuum P = -rho ?  numpy only.
import numpy as np
rng=np.random.default_rng(1)
# ---- Part 1: version A, harmonic chain with Morse bond, hbar=m=1
D,b,a0,m=50.0,1.0,1.0,1.0
V=lambda a:D*(1-np.exp(-b*(a-a0)))**2
kap=lambda a:2*D*b*b*(2*np.exp(-2*b*(a-a0))-np.exp(-b*(a-a0)))
def zp(a):                      # zero-point energy per site, 1D chain
    k=np.linspace(0,np.pi,2001)
    return 0.5*np.trapezoid(2*np.sqrt(abs(kap(a))/m)*np.abs(np.sin(k/2)),k)/np.pi
Ebar=lambda a:V(a)+zp(a)       # energy per site
def P(a,f,h=1e-5): return -(f(a+h)-f(a-h))/(2*h)   # P=-dE/dL, L=N a
print("A: stretch at fixed N (medium has no container)")
from math import isfinite
aa=np.linspace(0.9,1.8,901); amin=aa[np.argmin([Ebar(x) for x in aa])]
print(" a_min=%.4f  P_total(a_min)=%.2e  (rho per length=%.4f)"%(amin,P(amin,Ebar),Ebar(amin)/amin))
print(" zero-point part alone at a0: w=P/rho=%.3f (rho=%.4f P=%.4f)"%(P(a0,zp)/(zp(a0)/a0),zp(a0)/a0,P(a0,zp)))
print(" total energy w at equilibrium = %.2e  -> rho+P = rho"%(P(amin,Ebar)/(Ebar(amin)/amin)))
# ---- B: grains created at fixed per-grain energy: E=eps*N, L=ell*N
eps,ell=Ebar(amin),amin
print("B: grain creation: dE/dL=eps/ell, P=-rho exactly:",-eps/ell,"rho",eps/ell)
# ---- Part 2: Poisson causal set, 1+1D; Lorentz invariance of T estimator
# T^{mu nu} estimator: sum over timelike pairs with tau<tau0 of dx^mu dx^nu/tau^2 / area
def est(rapid,n=4000,box=40.,tau0=1.):
    pts=rng.uniform(-box/2,box/2,(rng.poisson(n*1.0),2))  # density n/box^2? set below
    return pts
rho_d=4.0; L=60.; tau0=1.
def estimate(boost,reps=20):
    out=[]
    for r in range(reps):
        N=rng.poisson(rho_d*L*L); p=rng.uniform(-L/2,L/2,(N,2))
        c,s=np.cosh(boost),np.sinh(boost)
        t=c*p[:,0]+s*p[:,1]; x=s*p[:,0]+c*p[:,1]   # boosted frame coords
        o=np.argsort(t); t,x=t[o],x[o]
        mask=(abs(x)<L/4)&(abs(t)<L/4)
        S=np.zeros((2,2))
        idx=np.where(mask)[0]
        for i in idx:
            dt=t-t[i]; dx=x-x[i]; tau2=dt*dt-dx*dx
            sel=(dt>0)&(tau2>0)&(tau2<tau0**2)
            w=1.0/tau2[sel]
            S[0,0]+=np.sum(dt[sel]**2*w); S[1,1]+=np.sum(dx[sel]**2*w); S[0,1]+=np.sum(dt[sel]*dx[sel]*w)
        out.append(S/(L/2)**2)
    out=np.array(out); return out.mean(0),out.std(0)/np.sqrt(reps)
print("B: causal-set estimator S^{mu nu} (invariant cutoff tau<1), components T00,T11,T01 by boost")
for bst in [0,0.5,1.0]:
    m_,e_=estimate(bst,reps=3)
    print(" boost y=%.1f  T00=%.2f+-%.2f  T11=%.2f+-%.2f  T01=%.2f+-%.2f  ratio T11/T00=%.2f"%(bst,m_[0,0],e_[0,0],m_[1,1],e_[1,1],m_[0,1],e_[0,1],m_[1,1]/m_[0,0]))
