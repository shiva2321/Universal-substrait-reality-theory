"""E520/r525: (A) Nielsen-Ninomiya on a lattice Weyl medium; (B) a chiral edge mode survives disorder.
(A) H(k)=sin kx sx + sin ky sy + sin kz sz on the cubic lattice: count nodes and their chirality.
(B) Qi-Wu-Zhang Chern insulator (2D) with random on-site disorder + random mass: spectral flow of
    in-gap edge states under flux insertion theta (Hellmann-Feynman dE/dtheta) gives net chirality per edge.
"""
import numpy as np, itertools
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1]).astype(complex)

# ---- (A) naive lattice Weyl: chirality = sign det Jacobian at each node
tot=0; nodes=0; pos=0; neg=0
for k in itertools.product([0,np.pi],repeat=3):
    J=np.diag([np.cos(x) for x in k])      # d(sin k_i)/dk_i
    ch=int(np.sign(np.linalg.det(J))); nodes+=1; tot+=ch; pos+=(ch>0); neg+=(ch<0)
print(f"(A) naive lattice Weyl: {nodes} nodes, {pos} right, {neg} left, net chirality {tot}")
# Wilson-like term sum(1-cos k) multiplies identity for a 2-band Weyl: cannot gap a node (no 2x2 matrix anticommutes with all three sigma)
# check: any 2x2 matrix M anticommuting with sx,sy,sz?
M=np.zeros((2,2),complex)
A=np.vstack([ (np.kron(s,np.eye(2))+np.kron(np.eye(2).T,s.T)).reshape(4,4) for s in (sx,sy,sz)])
# solve {s_i,M}=0 as linear system on vec(M)
rows=[]
for s in (sx,sy,sz):
    rows.append(np.kron(np.eye(2),s)+np.kron(s.T,np.eye(2)))   # vec(sM+Ms) with column-stacking
R=np.vstack(rows); u,sv,vh=np.linalg.svd(R)
print("    smallest singular values of anticommutation system (0 would mean a gapping term exists):",np.round(sv[-2:],3))

# ---- (B) disordered Chern insulator ribbon
def ribbon(Lx,Ly,theta,W,Wm,rng,m=-1.0):
    N=Lx*Ly; idx=lambda x,y:(x*Ly+y)
    H=np.zeros((2*N,2*N),complex); V=np.zeros_like(H)  # V = dH/dtheta/ (velocity along x per Lx)
    for x in range(Lx):
        for y in range(Ly):
            i=idx(x,y)
            onsite=W*(rng.random()-.5); dm=Wm*(rng.random()-.5)
            H[2*i:2*i+2,2*i:2*i+2]+= onsite*np.eye(2)+(m+dm)*sz
            # hop +x with twist phase e^{i theta/Lx}
            j=idx((x+1)%Lx,y); ph=np.exp(1j*theta/Lx)
            T=(sz/2 - 1j*sx/2)       # (cos kx sz + sin kx sx)-> hop term
            Hx=ph*T
            H[2*j:2*j+2,2*i:2*i+2]+=Hx; H[2*i:2*i+2,2*j:2*j+2]+=Hx.conj().T
            V[2*j:2*j+2,2*i:2*i+2]+=1j/Lx*Hx; V[2*i:2*i+2,2*j:2*j+2]+=(1j/Lx*Hx).conj().T
            if y+1<Ly:
                j=idx(x,y+1); Ty=(sz/2 - 1j*sy/2)
                H[2*j:2*j+2,2*i:2*i+2]+=Ty; H[2*i:2*i+2,2*j:2*j+2]+=Ty.conj().T
    return H,V
def run(W,Wm,seed,Lx=16,Ly=20,gap=0.6,nth=5):
    rng=np.random.default_rng(seed); res={'top':0.,'bot':0.,'ntop':0,'nbot':0}
    state=rng.bit_generator.state
    for th in np.linspace(0,2*np.pi,nth,endpoint=False)+0.3:
        rng.bit_generator.state=state     # same disorder at every theta
        H,V=ribbon(Lx,Ly,th,W,Wm,rng)
        # velocity along x: dH/dtheta computed numerically instead (robust)
        e,U=np.linalg.eigh(H); sel=np.where(abs(e)<gap)[0]
        rng.bit_generator.state=state
        h2,_=ribbon(Lx,Ly,th+1e-5,W,Wm,rng); rng.bit_generator.state=state
        dH=(h2-H)/1e-5
        for s in sel:
            psi=U[:,s]; w=np.abs(psi)**2; w=w.reshape(Lx*Ly,2).sum(1).reshape(Lx,Ly).sum(0)
            if w[:Ly//2].sum()>0.9: key='bot'
            elif w[Ly//2:].sum()>0.9: key='top'
            else: continue
            res[key]+= (psi.conj()@dH@psi).real; res['n'+key]+=1
    return {k:(v/nth if k in('top','bot') else v/nth) for k,v in res.items()}
print("(B) mean dE/dtheta summed over in-gap edge states (sign = chirality), in-gap edge states per flux point")
for W,Wm in [(0,0),(0.6,0.6),(1.2,1.2),(2.4,2.4)]:
    out=[run(W,Wm,s) for s in range(3)]
    t=np.mean([o['top'] for o in out]); b=np.mean([o['bot'] for o in out])
    nt=np.mean([o['ntop'] for o in out]); nb=np.mean([o['nbot'] for o in out])
    print(f"  disorder W={W:3.1f} dm={Wm:3.1f}:  top slope {t:+.3f} (n={nt:.1f})  bottom slope {b:+.3f} (n={nb:.1f})  sum {t+b:+.3f}")
