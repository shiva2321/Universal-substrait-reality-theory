# r598: Shivam's idea 4. Maxwell z=2d rigid net, grow+relax. (a) kNN-6-ish graph built from grains in D dims: d_H, d_S for D=2..5
# (b) does a 4D spring net with z~6 relax into 3D? (c) cubic lattice control: d_S small-t drop.
import numpy as np, scipy.sparse as sp
from scipy.spatial import cKDTree
rng=np.random.default_rng(1)
def graph(X,k):
    t=cKDTree(X); _,idx=t.query(X,k+1); n=len(X); r=np.repeat(np.arange(n),k); c=idx[:,1:].ravel()
    A=sp.coo_matrix((np.ones(len(r)),(r,c)),shape=(n,n)).tocsr(); A=((A+A.T)>0).astype(float); return A
def dS(A,ts,nsrc=30):
    n=A.shape[0]; deg=np.asarray(A.sum(1)).ravel(); P=sp.diags(1/deg)@A   # lazy not needed; bipartite parity: use lazy walk
    P=0.5*(sp.eye(n)+P).tocsr()
    srcs=rng.choice(n,nsrc,replace=False); Pm=np.zeros((n,nsrc)); Pm[srcs,np.arange(nsrc)]=1
    ret=[];  tmax=max(ts); out={}
    cur=Pm
    for t in range(1,tmax+1):
        cur=P.T@cur        # prob dist
        if t in ts: out[t]=np.mean(cur[srcs,np.arange(nsrc)])
    return out
def dH(A,nsrc=30):
    from scipy.sparse.csgraph import shortest_path
    n=A.shape[0]; srcs=rng.choice(n,nsrc,replace=False)
    D=shortest_path(A,indices=srcs,unweighted=True)
    mx=int(np.nanmax(D[np.isfinite(D)])); V=np.array([[ (D[i]<=r).sum() for r in range(mx+1)] for i in range(nsrc)]).mean(0)
    r=np.arange(mx+1); m=(r>=3)&(V<0.2*n)
    return (np.polyfit(np.log(r[m]),np.log(V[m]),1)[0] if m.sum()>=3 else np.nan), mx
def report(name,A,ts=(1,2,4,8,16,32,64,128)):
    p=dS(A,list(ts)); ks=sorted(p); loc=[]
    for a,b in zip(ks[:-1],ks[1:]): loc.append(-2*np.log(p[b]/p[a])/np.log(b/a))
    dh,mx=dH(A)
    print(f"{name:34s} meandeg={A.sum()/A.shape[0]:5.2f} d_H={dh:5.2f} (rmax {mx})  d_S local slopes t=1..128: "+" ".join(f"{x:4.2f}" for x in loc),flush=True)
print("(a) random grains in D dims, kNN graph (k chosen so mean degree ~6; N=4000)")
for D,k in ((2,3),(3,3),(4,3),(5,3)):
    X=rng.random((4000,D)); report(f"D={D}, k={k} union-kNN",graph(X,k))
for D in (2,3,4,5):
    X=rng.random((4000,D)); report(f"D={D}, k=6 union-kNN",graph(X,6))
print("(c) control: cubic lattice 16^3 (z=6)")
L=16; idx=np.arange(L**3).reshape(L,L,L); rows=[];cols=[]
for ax in range(3):
    a=idx; b=np.roll(idx,-1,axis=ax); rows+=list(a.ravel()); cols+=list(b.ravel())
A=sp.coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(L**3,L**3)).tocsr(); A=((A+A.T)>0).astype(float); report("cubic lattice periodic",A)
print("(b) 4D spring net, z~6 bonds (3-NN union), grow-relax: 20 relax cycles with neighbour re-pick; flatness by PCA")
N=2000; X=rng.random((N,4))*(N**0.25)   # unit mean spacing
for cycle in range(21):
    A=graph(X,3); r,c=A.nonzero(); 
    for step in range(30):
        d=X[c]-X[r]; L_=np.linalg.norm(d,axis=1)+1e-9; f=(L_-1.0)[:,None]*d/L_[:,None]   # spring rest length 1
        g=np.zeros_like(X); np.add.at(g,r,f); X=X+0.05*g
    if cycle in (0,10,20):
        ev=np.linalg.eigvalsh(np.cov(X.T)); print(f"  cycle {cycle:2d}: meandeg={A.sum()/N:.2f} PCA eigenvalues(global)={np.round(ev[::-1],1)}")
A=graph(X,3); report("4D relaxed net (final)",A)
