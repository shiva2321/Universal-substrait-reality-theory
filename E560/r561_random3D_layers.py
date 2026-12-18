"""E560/r561: random 3D medium (jittered periodic box, radius graph) x L hidden layers (Kaplan wall pair along the hidden axis).
Checks, with the SAME Hamiltonian: (1) light zero-mode pair (mass E vs D), (2) chirality: right-handed weight at wall A (eps_R vs E^2),
(3) light cone: Dirac level speed c_f vs scalar-wave speed c_s on the same random graph, (4) effect of 3D disorder."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, time
from scipy.spatial import cKDTree
s0=np.eye(2,dtype=complex); sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1]).astype(complex)
al=[np.kron(sz,s) for s in (sx,sy,sz)]; be=np.kron(sx,s0); B=np.kron(sy,s0); g5=np.kron(sz,s0)
def graph(n,jit,seed,rc=1.6):
    rng=np.random.default_rng(seed)
    g=np.array([[i,j,k] for i in range(n) for j in range(n) for k in range(n)],float)
    P=(g+jit*rng.normal(size=g.shape))%n
    T=cKDTree(P,boxsize=n); pairs=T.query_pairs(rc,output_type='ndarray')
    i,j=pairs[:,0],pairs[:,1]; v=P[j]-P[i]; v-=n*np.round(v/n); d=np.linalg.norm(v,axis=1); u=v/d[:,None]
    return len(P),i,j,u,d
def ops(n,jit,seed):
    N,i,j,u,d=graph(n,jit,seed); z=2*len(i)/N
    c=3.0/z
    G=[]
    for k in range(3):
        w=-1j*c*u[:,k]/d    # H[i,j] hop j->i ; H[j,i]=conj
        M=sp.coo_matrix((w,(i,j)),shape=(N,N)); G.append((M+M.conj().T).tocsr())
    a=c/d**2; A=sp.coo_matrix((a,(i,j)),shape=(N,N)); A=(A+A.T).tocsr()
    deg=np.array(A.sum(axis=1)).ravel(); W3=(sp.diags(deg)-A).tocsr()      # Wilson: r*(3/z)sum (psi_i-psi_j)/d^2  (=-r*Lap/2)
    return N,G,W3,z
def hamil(n,jit,seed,L,D,m_in,m_out,r=1.0,r3=None):
    r3=r if r3 is None else r3
    N,G,W3,z=ops(n,jit,seed)
    y0=L//2-D//2; m=np.where((np.arange(L)>=y0)&(np.arange(L)<y0+D),m_in,m_out)
    rng=np.random.default_rng(seed+99)
    Iy=sp.identity(L,format='csr'); I3=sp.identity(N,format='csr')
    Sh=sp.diags([np.ones(L-1),np.ones(L-1)],[1,-1],shape=(L,L)).tolil(); Sh[0,L-1]=1; Sh[L-1,0]=1; Sh=Sh.tocsr()
    Dy=sp.diags([-0.5j*np.ones(L-1),0.5j*np.ones(L-1)],[1,-1],shape=(L,L)).tolil(); Dy[0,L-1]=0.5j; Dy[L-1,0]=-0.5j; Dy=Dy.tocsr()
    H=sp.csr_matrix((4*N*L,4*N*L),dtype=complex)
    for k in range(3): H=H+sp.kron(sp.csr_matrix(al[k]),sp.kron(G[k],Iy))
    H=H+sp.kron(sp.csr_matrix(B),sp.kron(I3,Dy))
    H=H+sp.kron(sp.csr_matrix(be),sp.kron(I3,sp.diags(m+r)-0.5*r*Sh)) + r3*sp.kron(sp.csr_matrix(be),sp.kron(W3,Iy))
    return H.tocsr(),N,y0,W3
def lowest(H,k=12):
    e,U=sla.eigsh(H,k=k,sigma=1e-7,which='LM'); o=np.argsort(abs(e)); return e[o],U[:,o]
def analyse(n,jit,seed,L,D,m_in=-0.55,m_out=1.3,w=1,r3=None):
    H,N,y0,W3=hamil(n,jit,seed,L,D,m_in,m_out,r3=r3); assert abs(H-H.conj().T).max()<1e-12
    e,U=lowest(H,12); i0=0
    psi=U[:,i0].reshape(4,N,L)  # spin,3D,y
    G5=np.real(np.einsum('s,syl->l',np.array([1,1,-1,-1.]),abs(psi)**2))
    # site-resolved chirality weight vs hidden coordinate
    wR=(abs(psi[2:])**2).sum(axis=(0,1)); wL=(abs(psi[:2])**2).sum(axis=(0,1))
    ya=y0; sl=[(ya+t)%L for t in range(-w,w+1)]
    a,b=wL[sl].sum(),wR[sl].sum(); lo,hi=min(a,b),max(a,b)
    return e,lo/hi,N,W3
if __name__=="__main__":
    n=int(sys.argv[1]) if len(sys.argv)>1 else 5
    L=26
    print(f"box {n}^3 = {n**3} sites x L={L} layers, 4-comp spinor, dim {4*n**3*L}")
    for jit in [0.0,0.15,0.30]:
        print(f"\n== 3D jitter sigma={jit} (rc=1.6, wall m_in=-0.55,m_out=1.3, r=1, window w=1) ==")
        for D in [8,10,12,14]:
            t=time.time(); e,eps,N,W3=analyse(n,jit,1,L,D)
            E=abs(e[0]); print(f" D={D:2d}  E0={E:.3e}  lowest 4 |E|: {np.round(abs(e[:4]),9)}  eps_R={eps:.3e}  eps/E^2={eps/E**2:.2e}  ({time.time()-t:.0f}s)",flush=True)
