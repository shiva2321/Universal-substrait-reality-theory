"""E560/r562: the chirality-leak FLOOR seen in r561 with 3D disorder. Does it scale with jitter, box size? Is it a lattice-momentum artefact?"""
import numpy as np, sys; sys.path.insert(0,'.')
from r561_random3D_layers import *
L=26;D=12
print("eps_R floor at D=12 (clean wall mass E~4e-5) vs jitter and box n; w=1")
for n in [4,5,6]:
    for jit in [0.0,0.05,0.10,0.15,0.30]:
        e,eps,N,_=analyse(n,jit,1,L,D); print(f" n={n} jit={jit:.2f}  E0={abs(e[0]):.2e}  eps_R={eps:.2e}",flush=True)
print("different disorder seeds, n=5 jit=0.15:",[f"{analyse(5,0.15,s,L,D)[1]:.2e}" for s in range(2,6)])
