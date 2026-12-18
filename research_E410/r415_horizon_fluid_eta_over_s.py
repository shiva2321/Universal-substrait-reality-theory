"""r415 (E410-E412): fluid = gravity at horizons? membrane eta/s, KSS, kinetic limit,
Gauss-Bonnet, Padmanabhan equipartition, layer of medium, viscous correction to analogue horizon.
Constants: CODATA 2018-ish. Everything labelled IDENTITY / INPUT / COMPUTED."""
import numpy as np
hbar, c, G, kB, pi = 1.054571817e-34, 299792458.0, 6.67430e-11, 1.380649e-23, np.pi

lP2 = hbar*G/c**3
lP = np.sqrt(lP2)
print("== 1. Membrane paradigm numbers (Damour 1978; Thorne-Price-Macdonald 1986) [IDENTITIES]")
eta_H = c**3/(16*pi*G)          # 2D shear viscosity of horizon fluid, kg/s
zeta_H = -eta_H                 # 2D bulk viscosity (negative)
s_H = kB/(4*lP2)                # entropy per area, J/K/m^2
print(f"eta_H = c^3/16piG = {eta_H:.4e} kg/s ; zeta_H = {zeta_H:.4e}")
print(f"s_H = k/(4 lP^2) = {s_H:.4e} J/K/m^2")
r = eta_H/s_H
print(f"eta/s = {r:.5e} ; hbar/(4 pi k) = {hbar/(4*pi*kB):.5e} ; ratio = {r/(hbar/(4*pi*kB)):.12f}")
print(f"surface resistivity 4pi/c (Gaussian) -> 4 pi /c *Z0/ (4pi eps0 ...) ~ {4*pi/ c * 4*pi*8.9875517923e9/ (4*pi) *0+376.73:.2f} ohm (377)")

print("\n== 2. Layer of medium that reproduces the horizon fluid (INPUT: 1 bit per Planck cell, KSS viscosity)")
s_m = kB/lP**3                  # entropy per volume, one k per Planck volume
eta_m = (hbar/(4*pi*kB))*s_m    # KSS-saturating 3D viscosity
d_from_eta = eta_H/eta_m
d_from_s = s_H/s_m
print(f"thickness needed to match eta: {d_from_eta/lP:.4f} lP ; to match s: {d_from_s/lP:.4f} lP  (both = 1/4: ratio fixed by KSS, not a new test)")
for bits in (1, 1/4, 4):
    s_m2 = bits*kB/lP**3; eta_m2 = (hbar/(4*pi*kB))*s_m2
    print(f"  bits per Planck vol={bits}: d = {s_H/s_m2/lP:.3f} lP")

print("\n== 3. Kinetic limit: quasiparticle (Boltzmann, massless, RTA) medium eta/s = k T tau/(5 hbar) * (hbar/k)")
# eta = (4/15) u tau, s = 4u/(3T)  -> eta/s = T tau/5
need = (1/(4*pi))*5          # k T tau / hbar needed to reach KSS
print(f"KSS requires k T tau/hbar = {need:.3f}  -> width Gamma=hbar/tau = {1/need:.2f} kT  (>~ kT: quasiparticles no longer defined)")
print("  weak coupling QCD tau kT/hbar >> 1 gives eta/s >> KSS; only strongly coupled / no-quasiparticle media approach it")

print("\n== 4. Data (typed in, with sources) in units of KSS = 1/4pi = 0.0796")
data = [("QGP near Tc (Bayesian, arXiv 2006.12499, 90% CI)", 0.17, 0.05),
        ("QGP 300 MeV", 0.23, 0.15),
        ("Unitary Fermi gas near Tc (order of; Cao 2011, Schaefer review)", 0.4, 0.2)]
for n, v, e in data:
    print(f"  {n}: eta/s={v}+-{e}  = {v*4*pi:.2f} x KSS (min {max(v-e,0)*4*pi:.2f})")
print("  Helium/water minima ~ order 10x / hundreds x KSS (from memory, KSS 2005 plot; not re-checked)")
print("  => no measured fluid is below KSS; the best ones are 1.5-3 x KSS. Horizon = exactly 1.")

print("\n== 5. Gauss-Bonnet gravity: eta/s = (1-4 lam)/4pi, causality lam<=9/100 (Brigante et al 2008)")
for lam in (0, 0.05, 0.09):
    print(f"  lam={lam}: eta/s = {(1-4*lam):.2f} x KSS")
print("  -> bound 0.64 KSS in that class; 1/N corrections to N=4 SYM raise it. KSS is 'universal' only for 2-derivative Einstein gravity.")

print("\n== 6. Padmanabhan equipartition E = (1/2) N k T, N = A/lP^2, T = hbar g/(2 pi c k)  [IDENTITY check]")
for M in (1.989e30, 5.972e24, 1.67e-27):
    for fac in (1.0, 2.0, 1e3):
        Rs = 2*G*M/c**2
        R = fac*Rs
        g = G*M/R**2
        A = 4*pi*R**2
        T = hbar*g/(2*pi*c*kB)
        E = 0.5*(A/lP2)*kB*T
        print(f"  M={M:.3e} kg R={fac}Rs: E/(Mc^2)={E/(M*c**2):.12f}")
print("  holds at ANY radius (Newtonian g, Komar): it is an identity of G, hbar, c definitions; it needs no horizon and no medium.")

print("\n== 7. Viscous correction to an analogue (sound) horizon in the medium: delta ~ nu*kappa/c^2")
for rh in (1e-3, 1.0, 3e3, 1.5e11, 1e26):
    nu = (hbar/(4*pi*kB))*(kB/lP**3)*0 + lP*c/(4*pi)   # kinematic viscosity at KSS, Planck density: eta/rho ~ lP c/4pi
    kappa = c/(2*rh)
    print(f"  r_h={rh:.1e} m: nu kappa/c^2 = {nu*kappa/c**2:.2e}  (Planck-density medium; negligible)")

print("\n== 8. Gravity-wave check: sound vs graviton (counting) [IDENTITIES]")
print("  Navier-Stokes sound: 1 scalar mode (+2 shear per direction); GR graviton: 2 tensor polarisations, no scalar. Different field content in the bulk.")
print("  Membrane has dimension d-1=2 fluid for a d=4 spacetime: fluid lives ON the horizon, not in the bulk.")
