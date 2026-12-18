"""r497 (r428 with vectorised edges, N up to 8000): r428: one cell complex, two species: do 'photon' (Whitney 1-form curl-curl, PEC cube) and a 'fermion component'
(0-form sector of a Dirac-Kahler fermion, D^2 = Hodge Laplacian, Neumann cube) see the same light speed on a RANDOM
3D Delaunay mesh (Poisson points + points on the 6 faces so the hull is the exact cube)?
Both are built from the same d and the same metric, so a speed gap can only be a grain-scale (a k)^2 effect.
Exact cube spectra: Neumann k^2=pi^2(m^2+n^2+p^2); PEC omega^2=pi^2(m^2+n^2+p^2), at most one index 0.  numpy+scipy."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys
from scipy.spatial import Delaunay
def mesh(N,seed):
    rng=np.random.default_rng(seed)
    pts=[rng.random((N,3))]
    nb=int(round(N**(2/3)*1.0))
    for ax in range(3):
        for v in (0.,1.):
            q=rng.random((nb,3)); q[:,ax]=v; pts.append(q)
    c=np.array([[i,j,k] for i in (0.,1.) for j in (0.,1.) for k in (0.,1.)]); pts.append(c)
    P=np.vstack(pts); P[:N]=np.clip(P[:N],1e-3,1-1e-3)
    tri=Delaunay(P); T=tri.simplices
    A=np.stack([P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]],P[T[:,3]]-P[T[:,0]]],axis=2)
    d=np.linalg.det(A); keep=np.abs(d)>1e-12
    return P,T[keep],A[keep],d[keep]
def fem(P,T,A,d):
    nt=len(T); V=np.abs(d)/6
    Ai=np.linalg.inv(A)  # rows -> grad lambda_1..3
    g=np.zeros((nt,4,3)); g[:,1:,:]=Ai; g[:,0,:]=-Ai.sum(1)
    Q=(np.ones((4,4))+np.eye(4))/20
    gg=np.einsum('tai,tbi->tab',g,g)
    # scalar P1
    S=V[:,None,None]*gg; Mm=V[:,None,None]*Q[None]
    I=np.repeat(T[:,:,None],4,2); J=np.repeat(T[:,None,:],4,1)
    n=len(P)
    S0=sp.coo_matrix((S.ravel(),(I.ravel(),J.ravel())),shape=(n,n)).tocsr()
    M0=sp.coo_matrix((Mm.ravel(),(I.ravel(),J.ravel())),shape=(n,n)).tocsr()
    # edges
    le=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
    u=np.stack([T[:,a] for a,b in le],1); v=np.stack([T[:,b] for a,b in le],1)
    sg=np.where(u>v,-1.0,1.0); lo=np.minimum(u,v); hi=np.maximum(u,v)
    n=len(P); code=lo.astype(np.int64)*n+hi
    uc,inv=np.unique(code,return_inverse=True); eid=inv.reshape(nt,6); ne=len(uc)
    key={(int(c//n),int(c%n)):k for k,c in enumerate(uc)}
    Me=np.zeros((nt,6,6)); Ke=np.zeros((nt,6,6)); cu=np.zeros((nt,6,3))
    for k,(a,b) in enumerate(le): cu[:,k]=2*np.cross(g[:,a],g[:,b])*sg[:,k,None]
    for k,(a,b) in enumerate(le):
        for l,(c,dd) in enumerate(le):
            m=(Q[a,c]*gg[:,b,dd]-Q[a,dd]*gg[:,b,c]-Q[b,c]*gg[:,a,dd]+Q[b,dd]*gg[:,a,c])*sg[:,k]*sg[:,l]
            Me[:,k,l]=V*m
    Ke=V[:,None,None]*np.einsum('tki,tli->tkl',cu,cu)
    I=np.repeat(eid[:,:,None],6,2); J=np.repeat(eid[:,None,:],6,1)
    M1=sp.coo_matrix((Me.ravel(),(I.ravel(),J.ravel())),shape=(ne,ne)).tocsr()
    K1=sp.coo_matrix((Ke.ravel(),(I.ravel(),J.ravel())),shape=(ne,ne)).tocsr()
    ed=np.array(sorted(key,key=key.get))
    onb=np.zeros(len(ed),bool)
    for ax in range(3):
        for v in (0.,1.):
            onb|=(np.abs(P[ed[:,0],ax]-v)<1e-12)&(np.abs(P[ed[:,1],ax]-v)<1e-12)
    return S0,M0,K1,M1,~onb
def eig(K,M,sigma,k):
    w=sla.eigsh(K.tocsc(),k=k,M=M.tocsc(),sigma=sigma,which='LM',return_eigenvectors=False)
    return np.sort(w)
pi2=np.pi**2
print("%6s %8s | scalar (Neumann): c^2 error of 3 modes at pi^2  |  photon (PEC): c^2 error of 3 modes at 2pi^2 | ratio c_ph/c_sc"%("N","tets"))
for N in [int(x) for x in sys.argv[1:]] or (1000,2000):
    P,T,A,d=mesh(N,3)
    S0,M0,K1,M1,free=fem(P,T,A,d)
    ws=eig(S0,M0,0.7*pi2,12); ws=ws[(ws>0.5*pi2)&(ws<1.5*pi2)][:3]
    Kf=K1[free][:,free]; Mf=M1[free][:,free]
    wp=eig(Kf,Mf,1.6*pi2,14); wp=wp[(wp>1.5*pi2)&(wp<2.5*pi2)][:3]
    es=ws/pi2-1; ep=wp/(2*pi2)-1
    print("%6d %8d | "%(N,len(T)),np.round(es*100,2),"pct | ",np.round(ep*100,2),"pct | %.4f"%np.sqrt(np.mean(wp)/(2*pi2)/(np.mean(ws)/pi2)),flush=True)
print("(entries in % of c^2; spread inside a triplet = anisotropy of the random mesh)")
