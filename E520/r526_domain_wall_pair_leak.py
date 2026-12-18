"""E520/r526: two domain walls (Jackiw-Rebbi / Kaplan) on a Wilson lattice medium.
Left-handed mode on wall A, right-handed mode on wall B. The pair gets a Dirac mass E ~ exp(-kappa D).
If the weak gauge field lives only near wall A, the 'right-handed' weak charge of the massive state is
the weight of the R mode near A. Test scaling: eps_R vs E (expect eps_R ~ E^2), robustness to bond disorder.
"""
import numpy as np
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1]).astype(complex)
def build(N,D,m_in=-0.55,m_out=1.3,r=1.0,noise=0.0,seed=0):
    rng=np.random.default_rng(seed)
    x0=N//2-D//2; inside=np.zeros(N,bool); inside[x0:x0+D]=True
    H=np.zeros((2*N,2*N),complex)
    for x in range(N):
        mx=(m_in if inside[x] else m_out)*(1+noise*(rng.random()-.5))
        H[2*x:2*x+2,2*x:2*x+2]+=(mx+r)*sz
        y=(x+1)%N; t=1+noise*(rng.random()-.5)
        hop=t*(-1j*sx/2 - r*sz/2)           # (T-T^dag)/2i * sx  and -r cos k sz
        H[2*y:2*y+2,2*x:2*x+2]+=hop; H[2*x:2*x+2,2*y:2*y+2]+=hop.conj().T
    return H,x0
def leak(N,D,w=4,**kw):
    H,x0=build(N,D,**kw); e,U=np.linalg.eigh(H); i=np.argmin(abs(e)); E=abs(e[i])
    psi=U[:,i].reshape(N,2)
    # chirality operator sigma_y: eigenvectors
    ev,evec=np.linalg.eigh(sy); psiy=psi@evec.conj()   # components along sigma_y=-1,+1
    wL=np.abs(psiy[:,0])**2; wR=np.abs(psiy[:,1])**2
    A=slice(x0-w,x0+w+1)                                 # gauge-field region near wall A (left wall)
    return E,wL[A].sum(),wR[A].sum(),wL.sum(),wR.sum()
N=600
print("clean medium: D  E_mass  w_(major)_in_A  w_(minor)_in_A  eps=minor/major")
rows=[]
for D in [6,8,10,12,14,16,20,24,28,32]:
    E,a,b,tl,tr=leak(N,D)
    hi,lo=(a,b) if a>b else (b,a)
    rows.append((D,E,lo/hi)); print(f"  {D:3d}  {E:.3e}   {hi:.4f}  {lo:.3e}   {lo/hi:.3e}   totals L={tl:.3f} R={tr:.3f}")
D,E,eps=map(np.array,zip(*rows))
k1=np.polyfit(D[:8],np.log(E[:8]),1)[0]; k2=np.polyfit(np.log(E[:8]),np.log(eps[:8]),1)[0]
print(f"fit: ln E vs D slope {k1:.3f} (kappa); ln eps vs ln E slope {k2:.3f} (expect 2)")
print("with 10% random bond/mass noise (5 seeds), D=20: E, eps")
for s in range(5):
    E,a,b,tl,tr=leak(N,20,noise=0.2,seed=s); hi,lo=(a,b) if a>b else (b,a)
    print(f"  seed {s}: E={E:.3e} eps={lo/hi:.3e}")
print("same 5 seeds, D=20, strong noise 60%:")
for s in range(5):
    E,a,b,tl,tr=leak(N,20,noise=1.2,seed=s); hi,lo=(a,b) if a>b else (b,a)
    print(f"  seed {s}: E={E:.3e} eps={lo/hi:.3e}")
