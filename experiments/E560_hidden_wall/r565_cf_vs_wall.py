"""E560/r565: wall-mode speed c_f/c_s (clean 3D, n=5) as the wall mass profile changes: is c_f = c_s automatic?"""
import numpy as np, sys; sys.path.insert(0,'.')
from r561_random3D_layers import *
L=26;D=12;n=5;k1=2*np.pi/n
H0,N,_,Wd=hamil(n,0.0,3,L,D,-0.55,1.3); cs=np.sqrt(2*sla.eigsh(Wd,k=3,sigma=-1e-3)[0][1])/k1
print(f"scalar c_s={cs:.3f}")
for mi,mo in [(-0.55,1.3),(-0.3,1.3),(-0.8,1.3),(-0.55,0.6),(-0.55,2.0),(-1.5,1.3)]:
    H,N,_,_=hamil(n,0.0,3,L,D,mi,mo); a=np.sort(abs(sla.eigsh(H,k=12,sigma=1e-7)[0]))
    print(f" m_in={mi:5.2f} m_out={mo:4.2f}  E0={a[0]:.1e}  c_f(shell1)={a[4]/k1:.3f},{a[8]/k1:.3f}  c_f/c_s={a[4]/k1/cs:.3f}")
