# E462: Do alpha or m_e track the medium's density (or lapse)?
Script: r471. Numbers typed from memory unless noted: MICROSCOPE final eta=(-1.5+-2.3+-1.5)e-15 (I used 5.5e-15 as ~2 sigma), Eot-Wash Be-Ti (0.3+-1.8)e-13, clock drift alpha-dot/alpha=(1.0+-1.1)e-18/yr (Filzinger 2023; I used 2.2e-18), quasar |da/a|<~2e-6 (ESPRESSO/UVES, a dipole claim of 1e-5 by Webb is disputed), Oklo |da/a|<1e-7 conservative (1e-8 claimed), CMB ~3e-3. Check before quoting.

## Setup
alpha ~ rho_medium^p. Two places density matters:
1. Cosmic. If the medium dilutes with expansion (A: rho~a^-3) alpha drifts by 3p ln(1+z). If expansion is new grains at constant density (B / E461 picture) there is NO cosmic drift for any p.
2. Local. If the medium's state is tied to the lapse, delta ln alpha = k Phi/c^2 with k = p*eps (eps ~ 1).

## Limits (A, dilution)
- Atomic clocks: |p| < 1e-8. Oklo (z 0.14): < 2.5e-7. Quasars (z~1.5): < 7e-7. CMB: < 1.4e-4.
- Same bound (1e-8 level) holds for m_e tracking, now added to E314 (m_e cannot follow dynamical dark energy).

## Local / equivalence principle (the sharp one)
Test bodies feel a_i = g(1 + k dlnM_i/dln alpha). Coulomb fraction of mass: Be 4.9e-4, Ti 2.0e-3, Pt 4.1e-3 (liquid-drop). MICROSCOPE Ti-Pt: |k_alpha| < 2.7e-12; Be-Ti: < 2.3e-10. For m_e (electron mass fraction Ti 2.52e-4, Pt 2.19e-4): |k_e| < 1.7e-10. Clock comparisons (annual Phi change 1.65e-10) only reach k ~ 1e-6..1e-7, so the equivalence tests are ~4e5 stronger. The white-dwarf claim of da/a = 4e-5 at Phi/c^2 = 3e-4 would need k ~ 0.1: excluded by 11 orders (even if the WD result were real, it would need another cause).

## Verdict
Constants may not track the medium's density or lapse at any level that matters: |p| < ~1e-8 cosmically (A) and |k| < ~3e-12 locally, so "alpha moves with the medium" is dead as a cosmic effect and as a gravity-coupled effect, unless a screening mechanism hides it near matter (not built here). In B, constants simply do not drift. The prediction "no drift in alpha or m_e at the 1e-18/yr level, now and for z<6" is a clean falsifiable statement of both versions; the ESPRESSO/ELT quasar and clock comparisons would only test the A dilution form.
Not done: coupling to nucleon structure (quark masses, Lambda_QCD), screened (chameleon) forms, Oklo/Sm cross-section reanalysis.
