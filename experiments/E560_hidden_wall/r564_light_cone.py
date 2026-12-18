"""E560/r564: light cone on the same random 3D graph. Dirac wall-mode level speed c_f=sqrt(E1^2-E0^2)/k1 vs scalar-wave speed c_s=sqrt(lam1)/k1,
k1=2pi/n (box n, lattice spacing 1). Wall D=12 so E0~4e-5. Levels n=1 shell has 6 k-vectors: spread = anisotropy."""
import numpy as np, sys; sys.path.insert(0,'.')
from r561_random3D_layers import *
L=26;D=12;n=5;k1=2*np.pi/n
for jit in [0.0,0.10,0.15,0.30]:
    H,N,y0,W3=hamil(n,jit,3,L,D,-0.55,1.3)
    e,U=sla.eigsh(H,k=40,sigma=1e-7,which='LM'); a=np.sort(abs(e))
    # wall-mode Dirac levels: group |E| values (4 states each at k=0, 4*? at k!=0): take distinct levels below 1.5 k1
    lv=a[a<1.6*k1]; 
    # scalar
    ops_=ops(n,jit,3); Nn,G,Wd,z=ops_; lam=np.sort(sla.eigsh(Wd,k=14,sigma=-1e-3,which='LM')[0])
    lam1=lam[1:7]; cs=np.sqrt(2*lam1)/k1       # Wilson matrix Wd = -Lap/2  ->  lam = k^2 c_s^2/2
    print(f"jit={jit:.2f}  E0={a[0]:.2e}  n=1 shell |E|/k1 (first 8 above k=0): {np.round(a[4:12]/k1,3)}   scalar c_s shell: {np.round(cs,3)}")
