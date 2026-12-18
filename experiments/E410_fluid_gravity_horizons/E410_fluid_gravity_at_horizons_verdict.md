# E410-E412 (r415): Are fluids and heat the same as gravity? The horizon test

Date 2026-12-15. Question (Shivam, original goal): are fluid dynamics and thermodynamics one-to-one with, and the same as, gravity and quantum theory?
Script: `r415_horizon_fluid_eta_over_s.py`, output `r415_output.txt`. Status labels: IDENTITY = follows from the definitions, INPUT = typed in, COMPUTED = new here, ESTABLISHED = literature.

## Plain summary
1. At a horizon the match is exact, not a metaphor. Einstein's equations projected on a horizon ARE a Navier-Stokes equation (Damour 1978; Thorne-Price-Macdonald membrane paradigm). The horizon fluid has shear viscosity eta = c^3/16piG, bulk viscosity -c^3/16piG, and entropy density s = A/4 per area. So eta/s = hbar/4pi k exactly (checked: ratio 1.000000000000, an IDENTITY).
2. The same equations give heat laws: the first law dE = T dS with T = hbar kappa/2pi (Hawking/Unruh) and Jacobson's 1995 result (Einstein equation = thermodynamic equation of state of a local horizon). ESTABLISHED. Padmanabhan's equipartition E = (1/2) N kT also checks to 12 digits (E6), but it holds at every radius with no horizon needed: it is an identity of G, hbar, c, so it carries no extra evidence.
3. Fluid/gravity duality (Bhattacharyya, Minwalla et al 2008): Navier-Stokes of a conformal fluid in d dimensions is exactly Einstein gravity with negative cosmological constant in d+1 dimensions. Exact, but it is a DUALITY (the fluid sits on the boundary, gravity is in a higher-dimensional AdS bulk, large N, strong coupling). It does not say our 3+1 D gravity is a fluid in 3+1 D.
4. The KSS number 1/4pi is the exact value for any 2-derivative Einstein gravity (horizon or dual). Real fluids sit above it: QGP about 2.1x KSS near Tc (0.17, 90% range 0.12-0.22; arXiv 2006.12499), unitary Fermi gas several x, helium and water about ten to hundreds x. No measured fluid is below 1. Higher-derivative gravity gives 0.64x at most (Gauss-Bonnet, causality limit) so the number is a property of Einstein gravity, not of fluids in general.

## What the medium itself gives (COMPUTED)
- A layer of the medium reproduces the horizon fluid only if it has one bit per Planck volume AND viscosity at the KSS minimum; then the layer thickness needed is exactly lP/4 for both eta and s (E2). That is not a second test: eta/s is fixed once you demand KSS, and the thickness is fixed by the area law.
- A medium made of quasiparticles (phonons) needs kT*tau/hbar = 0.40 to reach KSS (Boltzmann, RTA; E3), i.e. width 2.5 kT. At that point quasiparticles no longer exist. So the USRT medium can match the horizon only if it is strongly coupled with no particle picture. A phonon lattice (version A as stated) has eta/s >> KSS and does not give the horizon values.
- Viscosity of the medium changes an analogue horizon by only nu*kappa/c^2 ~ 1e-34 (E7) for a Planck-density medium: invisible.
- The membrane fluid has NEGATIVE bulk viscosity, lives on a 2D surface, and is teleological (event horizon). It is not a normal fluid made of the medium; it is a rewriting of the constraint equations.

## Where fluid = gravity fails (IDENTITIES / ESTABLISHED)
- Away from horizons there is no Navier-Stokes form for Einstein's equations in 3+1 D. Sound has 1 scalar mode; gravity has 2 tensor polarisations and no scalar; a medium needs the flow rule (E150) and a flow-constraint field, which is already in the project's firm list.
- Verlinde-style entropic gravity (force = entropy gradient) is argued to conflict with ultracold-neutron bound-state data (Kobakhidze 2011); not re-checked here.
- Quantum theory: a fluid supplies Bohm/Madelung dynamics only for irrotational flow with a specific quantum potential; E110 and E203 already found that a classical local fluid cannot be quantum (Bell).
- Heat: horizon thermodynamics is exact, but in GR it is the thermodynamics of the horizon, not evidence that space is made of hot fluid; the area law entropy count needs a microscopic origin (here: medium entanglement, E19, G within 17 percent of Sakharov).

## Verdict (definitive)
- "Gravity is exactly equivalent to fluid dynamics and thermodynamics at a horizon": TRUE as mathematics, ESTABLISHED, and now checked in numbers here. Exact content: shear and bulk viscosity, eta/s = 1/4pi, first law, Navier-Stokes = Raychaudhuri/constraint.
- "Gravity everywhere is a fluid in the same space": NOT shown. The exact general result is a duality one dimension up, not an identity, and it is no evidence for a real medium. The real-medium reading needs strongly coupled, particle-less matter at Planck density with one bit per cell: possible, untestable now, and unlike the phonon lattice of version A.
- "Fluid and quantum theory are one": not supported (E110, E203).
- Decides nothing between A and B. The only new bite: version A as a phonon crystal cannot carry the horizon's eta/s; the medium must be a strongly coupled Planckian fluid. A cheap discriminator if anyone wants one: a future measured eta/s below 1/4pi in a stable 2-derivative system would break the whole picture.
- Caveat: unitary-gas and helium/water numbers are from memory/secondary sources; QGP from arXiv 2006.12499 as fetched.

## Open / next
Reproduce Damour-Navier-Stokes by direct perturbation of Schwarzschild (tidal heating check vs Poisson 2004) to turn "ESTABLISHED" into "computed here". Not done.
