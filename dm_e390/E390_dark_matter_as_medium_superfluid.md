# E390: Can dark matter be the medium itself (superfluid phase)? Verdict

*Date: 2026-12-15. Follows E370/E371. Scripts r395 (arithmetic) and r396 (SPARC). Details in E391 and E392.*

## In plain words

**The superfluid idea works as a model of galaxies, but the medium does not give it to us. It needs a second, hidden sector with at least four new constants, and it does not explain the number a0.** It is a good clothes-hanger for the data, not a consequence of the medium.

## What I tested, and what came out

| Question | Result |
|---|---|
| Does a superfluid phonon pull fit SPARC (147 galaxies, 2696 points)? | Yes, by design. Plain form g = g_b + sqrt(a0 g_b): 0.138 dex scatter with a0 fitted, but a bias that drifts from +0.05 dex (weak fields) to -0.07 dex (strong fields). The standard RAR and simple-MOND forms give 0.133 dex and no drift. The bare phonon sum is a slightly worse shape; the real model has a switch-off at high g_b that I did not code. |
| Does the superfluid explain a0 = cH0/2pi? | No. In that model a0 comes from the phonon parameters (mass m, scale Lambda, coupling alpha). H0 appears nowhere. The coincidence stays a coincidence (13% of simple coefficients would also fit, E370). |
| Is the condensate present in galaxies but not clusters? | Only for a narrow mass window. With my criterion (n lambda^3 > 2.6) the condensed radius scales as sigma^-1/2 m^-2, so a cluster (1000 km/s) differs from a galaxy (150 km/s) by only 2.6. Galaxies condensed out to 60 kpc and clusters only inside 300 kpc needs m = 2.1 to 7.5 eV. Inside 100 kpc: 3.6 to 7.5 eV. (Berezhiani-Khoury use 0.6 eV with a different argument; my simple criterion would condense clusters out to 3.7 Mpc at that mass.) |
| Can it get cold, and can it thermalise? | A 1 eV thermal relic free-streams about 460 Mpc (hot DM, ruled out). It must be made coherent and cold, with today-equivalent speed under about 33 m/s. To thermalise in a 10 Gyr halo it needs self-interaction sigma/m about 0.3 cm2/g in a big galaxy and about 3 cm2/g in a dwarf, against cluster limits near 0.5-1 cm2/g (literature, recalled). Needs a velocity-dependent cross-section. |
| Excess medium grains as DM | One extra grain in 10^123. In the flow rule only energy lumps source the flow, and uniform bag-like pressure has rho+P=0, so excess grains act like Lambda, not dust. Collapses into "particle DM". |
| Frozen flow / any fluid with sound speed | Must have c_s below 5e-5 c (Lyman-alpha) and zero pressure. That is cold dark matter again. A medium wave at c cannot do it. |
| Point defects (monopole-like) as DM | One per horizon at formation gives the right amount only if the defect mass and formation scale are about 4e11 GeV, 8 orders below Planck. Planck-scale defects overshoot by 10^30. So a new scale appears. |

## Constants each route needs (all new, none from the medium)

- Superfluid (Berezhiani-Khoury type): particle mass m, scale Lambda, coupling alpha (these fix a0), plus a self-interaction cross-section and a cold-production mechanism. About 4 to 5 numbers; a0 is output of three of them, not of cH0.
- Excess grains: 1 number (the 1e-123 excess), no mechanism.
- Frozen flow: sound speed about 0 and P=0 as inputs.
- Defects: one new scale 4e11 GeV.

## What it still leaves open, honestly

- Lensing: a scalar phonon pull needs a relativistic completion (disformal metric) to bend light. In medium words that means making the clock field dynamical (E371). Not built here.
- Bullet Cluster: the mass-follows-galaxies offset favours collisionless matter in clusters. The superfluid route handles that only because clusters are in the normal phase, which my criterion makes marginal.
- CMB peaks: not computed here. Any cold, pressureless, weakly coupled component (all four routes after the cuts above) matches; the CMB therefore does not separate them.
- Cluster mass deficit (MOND-like pull falls about a factor 2 short in clusters): literature, not checked here.

## Verdict

1. "Dark matter is the medium's superfluid" is **alive as a model, dead as a consequence**. The medium as built (E150, E190-193, E370) has no ingredient that gives it.
2. The bold version that would be a real discovery, **a0 set by the medium's own condensation scale tied to H**, is not supplied by any route here. It stays as the high-redshift RAR test of E371: a0 about H(z) predicts 3 times more at z about 2.
3. Next decisive tests: high-z RAR; a lensing-capable (disformal) version with the dynamical clock field; velocity-dependent self-interaction check against dwarfs and clusters together.
