# r556: ONE wall pair/hidden direction doing three jobs: light electron (E290), left-only weak force (E520), lepton ladder (E510).
# What does tying them together predict, and what bound does data put on the wall scale M?
import numpy as np, math
K=5.5e3          # eps_R = K (m/M)^2 from E520 r526 toy (1D, factor ~10 scatter with noise)
kappa=0.80       # per-site decay of the wall-pair mass, r526 fit
m={'e':0.51100e-3,'mu':0.105658,'tau':1.77693}
MPl=1.2209e19
print("layers needed for each lepton, D = ln(M/m)/kappa")
for M,name in [(1e3,'M=1 TeV'),(MPl,'M=M_Planck')]:
    print(name,{k:round(math.log(M/v)/kappa,1) for k,v in m.items()})
print("gaps in sites (kappa=0.80): e-mu %.2f, mu-tau %.2f (not integers; E510 ratio 1.889)"%(5.3316/kappa,2.8224/kappa))
print("\nright-handed leak eps_R = K (m/M)^2")
for M in [1e3,1e4,1e5]:
    print(f" M={M:.0e} GeV:",{k:f"{K*(v/M)**2:.2e}" for k,v in m.items()})
print("ratio eps(tau)/eps(e) = %.2e, eps(mu)/eps(e)=%.2e (pure mass^2: no free parameter)"%((m['tau']/m['e'])**2,(m['mu']/m['e'])**2))
# data bound: PDG 2020 tau review: |g^V_RR| < 0.17 (95% CL, tau->e nu nu); read as amplitude. eps_R as weight ~ |g|^2.
for lab,b in [("eps_R<0.17^2=0.029 (weight reading)",0.17**2),("eps_R<0.17 (amplitude-like reading)",0.17)]:
    for Kk in [K/10,K,K*10]:
        Mmin=m['tau']*math.sqrt(Kk/b)
        print(f"{lab}; K={Kk:.1e}: wall scale M > {Mmin:.0f} GeV")
# electron e-fold budget at the bound: with M>=0.8 TeV the electron needs >= ln(M/me)/kappa sites
Mm=m['tau']*math.sqrt(K/0.17**2)
print("at M=%.0f GeV electron needs %.1f sites; at Planck 64 sites"%(Mm,math.log(Mm/m['e'])/kappa))
# note: this is the SAME M0 e^{-M0 d} mechanism as E290; E290 said 14.5 e-folds at 1 TeV.
