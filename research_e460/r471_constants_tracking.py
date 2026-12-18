"""E462/r471: alpha or m_e tracking the medium's density/lapse: limits.
Chain: delta ln alpha = k * Phi/c^2 (k = p*eps, p=dln alpha/dln rho_medium, eps = dln rho_med/(Phi/c^2) ~ 1 if clock rate = medium state).
"""
import numpy as np
H0=70.0; yr=3.156e7; H0yr=H0*1e3/3.0857e22*yr   # per year
print('3*H0 per yr = %.3e'%(3*H0yr))
# sensitivities dln M/dln alpha ~ Coulomb energy / M ; dln M/dln m_e ~ Z m_e/M  [liquid-drop level]
def cou(Z,A): return 0.711*Z*(Z-1)/A**(1/3)/ (A*931.494)
def me(Z,A): return Z*0.511/(A*931.494)
mats={'Be':(4,9.012),'Ti':(22,47.867),'Pt':(78,195.08)}
for k,(Z,A) in mats.items(): print(k,'Coulomb frac %.2e  electron-mass frac %.2e'%(cou(Z,A),me(Z,A)))
dTP=cou(*mats['Pt'])-cou(*mats['Ti']); dTPe=me(*mats['Ti'])-me(*mats['Pt'])
dBT=cou(*mats['Ti'])-cou(*mats['Be']); 
eta_micro=5.5e-15   # ~2 sigma of (-1.5+-2.3stat+-1.5syst)e-15 (MICROSCOPE final 2022) [typed]
eta_wagner=3.6e-13  # ~2sigma Be-Ti (0.3+-1.8)e-13 [typed]
print('\nEP-limit |k| < eta/Delta  (a_i = g(1+k dlnM_i/dln alpha)):')
print('  alpha: MICROSCOPE Ti-Pt Delta=%.2e -> |k_alpha|<%.1e ;  Be-Ti Delta=%.2e -> %.1e'%(dTP,eta_micro/dTP,dBT,eta_wagner/dBT))
print('  m_e : MICROSCOPE Delta=%.2e -> |k_e|<%.1e'%(dTPe,eta_micro/dTPe))
print('\nOther limits on p (alpha ~ rho_medium^p):')
cl=2.2e-18  # 2-sigma bound on |alpha-dot/alpha| per yr from Yb+/Sr/Cs [Filzinger 2023: (1.0+-1.1)e-18; typed]
print('  clock drift, medium DILUTING (A: rho~a^-3): |p| < %.1e'%(cl/(3*H0yr)))
oklo=1e-7; zO=0.14
print('  Oklo z=0.14 (|da/a|<1e-7 conservative): |p| < %.1e (A)'%(oklo/(3*np.log(1+zO))))
qso=2e-6; zq=1.5
print('  quasars (|da/a|<2e-6 at z~1.5, ESPRESSO/UVES): |p| < %.1e (A)'%(qso/(3*np.log(1+zq))))
cmb=3e-3
print('  CMB z=1100 (|da/a|<~3e-3): |p| < %.1e'%(cmb/(3*np.log(1101))))
print('  B (grains made at constant density): cosmic drift = 0 for any p; only local structure matters')
print('\nLocal potentials: Earth annual Phi/c^2 modulation = e GM/(a c^2) = %.2e ; Sun at Earth = %.2e ; Earth surface=%.1e ; WD=3e-4'%(0.0167*1.327e20/1.496e11/9e16,1.327e20/1.496e11/9e16,6.95e-10))
print('  clocks give |k_alpha| ~<1e-6..1e-7 (typed) -> EP is stronger by ~%.0e'%(1e-6/(eta_micro/dTP)))
