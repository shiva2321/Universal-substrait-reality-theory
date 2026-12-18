"""E560/r563: leak floor vs strength of the 3D Wilson term r3 (r3->0 mimics a 3D mesh much finer than the wall), and vs the dropped-diagonal gradient term.
n=4, D=12, L=26, jitter 0.15 and 0.30."""
import numpy as np, sys; sys.path.insert(0,'.')
from r561_random3D_layers import *
L=26;D=12;n=4
for jit in [0.15,0.30]:
    for r3 in [1.0,0.5,0.25,0.1,0.03]:
        e,eps,N,_=analyse(n,jit,1,L,D,r3=r3); print(f"jit={jit:.2f} r3={r3:.2f}  E0={abs(e[0]):.2e}  eps_R={eps:.2e}  eps/(jit*r3)^2={eps/(jit*r3)**2:.2f}",flush=True)
