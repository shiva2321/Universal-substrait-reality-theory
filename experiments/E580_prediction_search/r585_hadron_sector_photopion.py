"""E581 / r585: if hadrons sit on the same grain as the photon (candidate A), where does
photo-pion production (p + CMB -> p + pi0) switch off, and what happens to E141's
"photons 50x brighter" test?

Units: eV, Mpc.  Dispersion  E^2 = m^2 + p^2 + delta p^4,  delta = kappa*eta/E_P^2,
eta = -0.67 (photon value at Jacobson spacing, E141), kappa = fraction inherited by hadrons.
Threshold shift is computed with exact kinematics (mpmath, 60 digits) for head-on collisions
and then used as an additive shift Delta_s = 4 E d(eps_th) in the GR rate (Galaverni-Sigl style).
Cross section is a crude Delta(1232)+plateau model: only RATIOS and the switch-off energy matter.
"""
import numpy as np, mpmath as mp
from scipy.integrate import quad
mp.mp.dps = 60
EP = 1.2209e28; mp_ = 938.272e6; mpi = 134.977e6
kT = 8.617333e-5 * 2.7255
hbarc_cm = 1.97327e-5  # eV cm
MPC = 3.0857e24; C = 2.998e10
ETA = -0.67

def eps_th(E, delta):
    """Head-on photon energy threshold for p+gamma -> p+pi0 with LIV delta (eV^-2) on p and pi0."""
    d = mp.mpf(delta); p = mp.mpf(E)
    def En(q, m): return mp.sqrt(m*m + q*q + d*q**4)
    Ei = En(p, mp.mpf(mp_))
    best = None
    # scan fraction x of momentum on the proton, refine by golden section
    xs = [mp.mpf(0.80) + mp.mpf(i)/mp.mpf(400)*mp.mpf(0.2) for i in range(401)]
    def Ef(x): return En(x*p, mp.mpf(mp_)) + En((1-x)*p, mp.mpf(mpi))
    vals = [Ef(x) for x in xs]
    i = min(range(len(xs)), key=lambda k: vals[k])
    lo, hi = xs[max(i-1, 0)], xs[min(i+1, len(xs)-1)]
    g = (mp.sqrt(5)-1)/2
    for _ in range(80):
        a = hi - g*(hi-lo); b = lo + g*(hi-lo)
        if Ef(a) < Ef(b): hi = b
        else: lo = a
    D0 = Ei - Ef((lo+hi)/2)       # <0 above GR threshold requirement; D = D0 + 2 eps
    return float(-D0/2)

def sigma_mb(s):
    W = np.sqrt(s)/1e9
    Wth = (mp_+mpi)/1e9
    if W <= Wth: return 0.0
    bw = 0.5*(0.055**2)/((W-1.232)**2 + 0.055**2)
    pl = 0.12*(1-np.exp(-max(W-1.40, 0)/0.2)) if W > 1.4 else 0.0
    return (bw*(W < 1.5) + (bw*np.exp(-(W-1.5)/0.1) if W >= 1.5 else 0) + pl) * (1-np.exp(-(W-Wth)/0.03))

def rate(E, Ds):
    """interaction rate per Mpc for a proton of energy E, with s-shift Ds (eV^2).
    inner(eps) = (2E eps)^-2 * int sigma(s) (s + Ds - m^2) ds  over s from s_th to m^2+4E eps-Ds."""
    sth = (mp_+mpi)**2
    def inner(eps):
        smax = mp_**2 + 4*E*eps - Ds
        if smax <= sth: return 0.0
        pts = [x for x in [(1.232e9)**2, (1.5e9)**2] if sth < x < smax]
        v = quad(lambda s: sigma_mb(s)*(s + Ds - mp_**2), sth, smax, points=pts or None, limit=200)[0]
        return v/(2*E*eps)**2
    def integrand(eps):
        x = eps/kT
        if x > 600: return 0.0
        n = eps**2/(np.pi**2*hbarc_cm**3)/np.expm1(x)
        return n*inner(eps)*1e-27
    epsmin = max((sth + Ds - mp_**2)/(4*E), 1e-8)
    val = quad(integrand, epsmin, epsmin + 60*kT, limit=300, points=[epsmin+kT, epsmin+5*kT])[0]
    return 0.5*val*MPC     # per Mpc  (c cancels: rate/s * Mpc/c)

K = 0.2
Es = [3e18, 5e18, 1e19, 2e19, 3e19, 5e19, 6e19, 1e20, 2e20, 5e20]
kappas = [0, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 0.1]
out = []
print("photo-pion energy-loss length of a proton (Mpc), CMB only, crude cross section")
print("E (eV)    " + "".join(f"k={k:<9.0e}" for k in kappas))
res = {}
for E in Es:
    row = []
    for k in kappas:
        delta = k*ETA/EP**2
        e_th = eps_th(E, delta)
        e0 = eps_th(E, 0.0)
        Ds = 4*E*(e_th - e0)
        r = rate(E, max(Ds, 0.0))
        L = 1/(K*r) if r > 0 else np.inf
        res[(E, k)] = (L, e_th)
        row.append(L)
    print(f"{E:8.1e}  " + "".join(f"{L:<11.3g}" for L in row))
print()
print("threshold photon energy eps_th (eV), head-on:")
print("E (eV)    " + "".join(f"k={k:<9.0e}" for k in kappas))
for E in Es:
    print(f"{E:8.1e}  " + "".join(f"{res[(E,k)][1]:<11.3g}" for k in kappas))

# Photon-brightness factor (E141 definition, redone with LIV hadrons).
# photon energy E_g = E_p/10. l_gamma,GR from E141 table (CMB only), A: transparent -> cap at 3000 Mpc.
lg_E = np.array([6e18, 1e19, 2e19, 4e19, 8e19]); lg = np.array([1.6, 2.5, 4.6, 8.5, 16.0])
def lgGR(Eg): return float(np.exp(np.interp(np.log(Eg), np.log(lg_E), np.log(lg))))
LPAIR, LHUB, LCAP = 1500.0, 4000.0, 3000.0
print("\nB(E_gamma) = photon flux in A / photon flux in GR (toy; GR-pure-proton population)")
print("E_g(eV)   " + "".join(f"k={k:<9.0e}" for k in kappas))
for Ep in [6e19, 1e20, 2e20, 5e20]:
    Eg = Ep/10
    row = []
    for k in kappas:
        Lpi_k = res[(Ep, k)][0]; Lpi_0 = res[(Ep, 0)][0]
        tot_k = 1/(1/Lpi_k + 1/LPAIR + 1/LHUB); tot_0 = 1/(1/Lpi_0 + 1/LPAIR + 1/LHUB)
        # GR: photons survive l_gamma,GR; production rate 1/Lpi_0
        F_GR = (1/Lpi_0) / (1/tot_0 + 1/lgGR(Eg))
        F_A = (1/Lpi_k) / (1/tot_k + 1/LCAP)
        row.append(F_A/F_GR)
    print(f"{Eg:8.1e}  " + "".join(f"{b:<11.3g}" for b in row))
