"""E560/r560: how universal is K in eps_R = K (E/M)^2 ?  1D wall pair (r526 model) scanning wall parameters and gauge-field window w.
E in lattice units (M = 1/a, the wall's own cutoff)."""
import os
import numpy as np, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'E520_left_handed_weak'))
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1]).astype(complex)
def build(N,D,m_in,m_out,r):
    x0=N//2-D//2; H=np.zeros((2*N,2*N),complex)
    for x in range(N):
        mx=m_in if x0<=x<x0+D else m_out
        H[2*x:2*x+2,2*x:2*x+2]+=(mx+r)*sz
        y=(x+1)%N; hop=(-1j*sx/2 - r*sz/2)
        H[2*y:2*y+2,2*x:2*x+2]+=hop; H[2*x:2*x+2,2*y:2*y+2]+=hop.conj().T
    return H,x0
ev,evec=np.linalg.eigh(sy)
def K(D,m_in,m_out,r,w,N=400):
    H,x0=build(N,D,m_in,m_out,r); e,U=np.linalg.eigh(H); i=np.argmin(abs(e)); E=abs(e[i])
    psi=U[:,i].reshape(N,2)@evec.conj(); wL=abs(psi[:,0])**2; wR=abs(psi[:,1])**2
    A=slice(x0-w,x0+w+1); a,b=wL[A].sum(),wR[A].sum(); lo,hi=min(a,b),max(a,b)
    return E,lo/hi
print("K=eps/E^2, D chosen so E~1e-4..1e-6")
print("  m_in  m_out  r  w :  kappa(fit)  K")
for (mi,mo,r) in [(-0.55,1.3,1.0),(-0.3,1.3,1.0),(-0.8,1.3,1.0),(-0.55,0.6,1.0),(-0.55,2.0,1.0),(-0.55,1.3,0.5),(-1.5,1.3,1.0),(-0.2,0.3,1.0)]:
    for w in [1,4,16]:
        Es=[];Ks=[]
        for D in [14,18,22]:
            E,eps=K(D,mi,mo,r,w); Es.append(E); Ks.append(eps/E**2)
        kap=-np.polyfit([14,18,22],np.log(Es),1)[0]
        print(f"  {mi:5.2f} {mo:5.2f} {r:.1f} {w:2d} :  {kap:.3f}  K={Ks[0]:.2e} {Ks[1]:.2e} {Ks[2]:.2e}")
