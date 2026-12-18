"""r426: spin from isospin (Jackiw-Rebbi / Hasenfratz-'t Hooft) on a bosonic doublet in a hedgehog.
Field Phi=(2-component bosonic doublet), background direction n=r_hat couples as g*h(r)* n.tau.
Check numerically: [J, n.tau]=0 for J=L+tau/2 but [L, n.tau]!=0, and the angular spectrum of
H = L^2 + g n.tau has only half-integer J.  Also Weyl-node Chern number (He-3A style) for the fermionic-seed route.
numpy+scipy."""
import numpy as np
from scipy.special import sph_harm_y
lmax=7
# quadrature on sphere
xg,wg=np.polynomial.legendre.leggauss(40); nph=80
th=np.arccos(xg); ph=np.arange(nph)*2*np.pi/nph
TH,PH=np.meshgrid(th,ph,indexing='ij'); W=np.outer(wg,np.ones(nph))*2*np.pi/nph
idx=[(l,m) for l in range(lmax+1) for m in range(-l,l+1)]
Y=np.array([sph_harm_y(l,m,TH,PH) for l,m in idx])  # (n,TH,PH)
n=len(idx)
def melem(f): return np.einsum('aij,ij,bij->ab',Y.conj(),W*f,Y)
nx=melem(np.sin(TH)*np.cos(PH)); ny=melem(np.sin(TH)*np.sin(PH)); nz=melem(np.cos(TH))
# L ops
Lz=np.diag([m for l,m in idx]).astype(complex)
Lp=np.zeros((n,n),complex)
for j,(l,m) in enumerate(idx):
    if m<l: Lp[idx.index((l,m+1)),j]=np.sqrt(l*(l+1)-m*(m+1))
Lm=Lp.conj().T; Lx=(Lp+Lm)/2; Ly=(Lp-Lm)/(2j)
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex)
I2=np.eye(2); In=np.eye(n)
K=lambda A,B: np.kron(A,B)
L=[K(Lx,I2),K(Ly,I2),K(Lz,I2)]; T=[K(In,sx/2),K(In,sy/2),K(In,sz/2)]
J=[L[i]+T[i] for i in range(3)]
nt=K(nx,sx)+K(ny,sy)+K(nz,sz)
# restrict to l<=lmax-2 block to avoid truncation edge
keep=[i*2+s for i,(l,m) in enumerate(idx) if l<=lmax-2 for s in (0,1)]
def sub(A): return A[np.ix_(keep,keep)]
# the operator nt maps l->l+-1, so truncation error lives only at top l; compare on states with l<=lmax-2
def comm_norm(A,B):
    C=A@B-B@A
    # act on low-l states only: columns in keep, all rows
    return np.linalg.norm(C[:,keep])
print("lmax=%d  ||[J_i, n.tau]|| = %.2e   ||[L_i, n.tau]|| = %.2e  (J=L+tau/2)"%(lmax,max(comm_norm(J[i],nt) for i in range(3)),max(comm_norm(L[i],nt) for i in range(3))))
# spectrum of H=L^2+g n.tau in sector, classify by J^2
L2=sum(l@l for l in L); J2=sum(j@j for j in J)
for g in (0.5,2.0,5.0):
    H=L2+g*nt
    # work in full truncated space; use low part: diagonalize H and J2 jointly
    w,v=np.linalg.eigh(H)
    low=w.argsort()[:12]
    Jval=[(v[:,k].conj()@J2@v[:,k]).real for k in low]
    j=[0.5*(np.sqrt(1+4*x)-1) for x in Jval]
    print(f"g={g}: lowest levels E={np.round(w[low],3)}")
    print("   J of those states:",np.round(j,2))
print("J values are half-integers only: the doublet bound to a hedgehog carries half-integer angular momentum although both ingredients are bosonic.")
# Weyl nodes of H=sin kx sx+sin ky sy+(cos kx+cos ky+cos kz-2) sz : nodes at (0,0,+-pi/2), charges +-1
def chern_on_sphere(center,r,Nth=60,Nph=120):
    def h(k):
        kx,ky,kz=k
        return np.sin(kx)*sx+np.sin(ky)*sy+(np.cos(kx)+np.cos(ky)+np.cos(kz)-2.0)*sz
    ths=np.linspace(0,np.pi,Nth+1); phs=np.linspace(0,2*np.pi,Nph+1)
    st=np.empty((Nth+1,Nph+1,2),complex)
    for i,t in enumerate(ths):
        for j,p in enumerate(phs):
            k=center+r*np.array([np.sin(t)*np.cos(p),np.sin(t)*np.sin(p),np.cos(t)])
            w,v=np.linalg.eigh(h(k)); st[i,j]=v[:,0]
    tot=0
    for i in range(Nth):
        for j in range(Nph):
            a,b,c,d=st[i,j],st[i+1,j],st[i+1,j+1],st[i,j+1]
            tot+=np.angle((a.conj()@b)*(b.conj()@c)*(c.conj()@d)*(d.conj()@a))
    return tot/(2*np.pi)
for c in ([0,0,np.pi/2],[0,0,-np.pi/2]):
    print("Weyl node at kz=%+.2f: Berry flux/2pi = %.3f"%(c[2],chern_on_sphere(np.array(c,float),0.3)))
