"""E560/r566: wall-scale bound M > m sqrt(K/eps_max) from current limits; K range from r560/r561.
Limits (fetched 2026-12-16): PDG RPP2024 tau review Table 59.1 (95% CL): |g^V_RR|<0.17 (tau->e), <0.18 (tau->mu);
PDG RPP2020 muon-decay review (90% CL): |g^V_RR|<0.017, and Q_RR+Q_LR < 8.2e-4 (right-handed-muon weight). Electron: no decay test exists."""
import math
m={'e':0.51100e-3,'mu':0.105658,'tau':1.77693}
lim={'tau (weight, 0.17^2)':('tau',0.17**2),'tau (amplitude, 0.17)':('tau',0.17),'mu (weight, QRR+QLR<8.2e-4)':('mu',8.2e-4),'mu (amplitude, 0.017)':('mu',0.017),'mu (weight, 0.017^2)':('mu',0.017**2)}
Ks=[('K=40  (w=1, clean 1D/3D, r561)',41.6),('K=5.5e3 (w=4, E520 toy)',5.5e3),('K=1e5 (wider field, r560 w=4, m_in=-0.8 ~1e7 excluded)',1e5)]
print("M_min in GeV = m sqrt(K/eps_max)")
for kn,K in Ks:
    print(kn)
    for ln,(l,e) in lim.items(): print(f"   {ln:34s} M > {m[l]*math.sqrt(K/e):10.1f} GeV")
# what leak sizes would a lab see? at M=1,10 TeV, K=40 and 5.5e3
print("\npredicted weights eps_l=K(m/M)^2")
for M in [1e3,1e4]:
    for K in [41.6,5.5e3]:
        print(f" M={M:.0e} K={K:.3g}: "+", ".join(f"{k}:{K*(v/M)**2:.1e}" for k,v in m.items()))
print("\nneeded to be visible: Michel-parameter precision is ~1e-3..1e-2 for tau, ~1e-4 (weight) for mu -> tau needs eps>~1e-2 => M<%.0f GeV (K=40), %.0f GeV (K=5.5e3)"%(m['tau']*math.sqrt(41.6/1e-2),m['tau']*math.sqrt(5.5e3/1e-2)))
print("mu: weight eps>~8e-4 =>  M<%.0f GeV (K=40), %.0f GeV (K=5.5e3)"%(m['mu']*math.sqrt(41.6/8.2e-4),m['mu']*math.sqrt(5.5e3/8.2e-4)))
