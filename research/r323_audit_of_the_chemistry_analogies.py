"""
r323 / E318 -- Audit of the chemistry analogies in CHEMISTRY_FOUNDATIONS_FOR_REALITY_RESEARCH.md and encyclopedia Vol. I.

That document (a Gemini draft, spot-checked in E51) maps chemistry mechanisms onto the substrate: polaron -> mass, ligand-field splitting
-> generations, London dispersion -> gravity, superexchange -> entanglement, aromatic rings -> protected loops, Jahn-Teller -> symmetry
breaking, conical intersection -> spin-1/2, Debye screening -> Yukawa forces, Born-Oppenheimer -> adiabatic separation.  The chemistry in
the document is standard and mostly correct; the question here is whether each MAPPING survives a number.  Four checks are computed;
the rest are judged against entries already in the project.

[typed] = literature numbers from memory (C6 coefficients from the standard tables; Tang & Toennies, Derevianko).
Run: python3 research/r323_audit_of_the_chemistry_analogies.py   (instant)
"""
import math
import os
import sys

import numpy as np
from scipy import constants as sc

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r323_audit_of_the_chemistry_analogies"
R = Report(NAME)
EH = sc.physical_constants["Hartree energy"][0]
A0 = sc.physical_constants["Bohr radius"][0]
AMU = sc.physical_constants["atomic mass constant"][0]

# ---------------------------------------------------------------------------------------------------------------
R.section("A. 'London dispersion forces are the analogue of gravity' (doc section 2.5): strength, range and universality")
# ---------------------------------------------------------------------------------------------------------------
c6 = {"H": (6.499, 1.008), "He": (1.461, 4.0026), "Ne": (6.383, 20.18), "Ar": (64.30, 39.95), "Kr": (129.6, 83.80), "Xe": (285.9, 131.29), "Cs": (6851.0, 132.91)}
R("  C6 coefficients (hartree bohr^6) and atomic masses (u) [typed]:")
G = sc.G
rows = []
for el, (C6, m) in c6.items():
    C6_SI = C6 * EH * A0**6               # J m^6
    mass = m * AMU
    r = 1e-9                              # 1 nm
    Vd = C6_SI / r**6
    Vg = G * mass**2 / r
    rows.append((el, C6_SI, mass, Vd / Vg, C6 / m**2))
    R(f"    {el:2s}: V_disp(1 nm) = {Vd/sc.e:9.2e} eV, V_grav(1 nm) = {Vg/sc.e:9.2e} eV, ratio {Vd/Vg:9.2e};  C6/m^2 = {C6/m**2:8.3f} (hartree bohr^6 per u^2)")
spread = max(r[4] for r in rows) / min(r[4] for r in rows)
_lo = min(r[3] for r in rows); _hi = max(r[3] for r in rows)
R(f"  1. STRENGTH: dispersion exceeds gravity at 1 nm by {_lo:.0e} to {_hi:.0e} (1e27 to 1e30): an atom's 'gravity' would be dominated by it, so it cannot BE gravity (the same atoms fall as 1/r^2).")
R(f"  2. UNIVERSALITY: the coupling per mass^2 (C6/m^2) varies by a factor {spread:.0f} between species (Ne 0.016 .. Cs 0.39 .. H 6.4); gravity is universal to 1.5e-15 (MICROSCOPE, [typed]).")
R(f"     So dispersion violates the equivalence principle by O(1) where the limit is 1e-15: killed by ~17 orders (spread 408 vs limit 1.5e-15).")
# range: where would V_disp equal V_grav (non-retarded)?
for el in ("H", "Cs"):
    C6_SI = [r for r in rows if r[0] == el][0][1]
    m = [r for r in rows if r[0] == el][0][2]
    r_cross = (C6_SI / (G * m**2)) ** 0.2
    R(f"  3. RANGE: for {el}-{el} dispersion r^-6 would equal gravity's r^-1 only at r = {r_cross:.1e} m (non-retarded; retardation r^-7 beyond ~ 50 nm pushes it further out).")
R("  Verdict: wrong exponent, wrong strength, wrong universality.  Dispersion is a good analogue of VACUUM-FLUCTUATION forces between neutral bodies (Casimir), not of gravity.")

# ---------------------------------------------------------------------------------------------------------------
R.section("B. 'Ligand-field splitting is the origin of generations' (doc section 2.3): what a symmetry splitting can and cannot give")
# ---------------------------------------------------------------------------------------------------------------
R("  A symmetry splitting gives levels E0 + c_i Delta with rational coefficients c_i fixed by the group (octahedral d: +0.6, -0.4; tetragonal adds more).")
R("  Masses 1 : 206.77 : 3477.2 need three numbers.  With two free parameters (E0, Delta) and fixed c_i the first two masses fix both and the third is a prediction.")
m = np.array([1.0, 206.768283, 3477.23])
R(f"    ratio of level differences needed: (m2 - m1)/(m3 - m1) = {(m[1]-m[0])/(m[2]-m[0]):.4f}.  Octahedral/tetragonal coefficient sets give 0.1..1, simple rationals such as 1/17 would be needed.")
R(f"  The electron is {m[0]/m[1]:.1e} of the muon: the lightest level m = E0 + c_1 Delta can only be that small if E0 cancels c_1 Delta to {m[0]/m[1]:.0e} relative: a tuning, the same wall as E271.")
R("  Real ligand splittings are 10-50% of the level energy and never produce a 1:200 hierarchy without such a cancellation.  Verdict: a symmetry gives labels and ratios of order one;")
R("  the exponential hierarchy has to come from elsewhere (E70/E71 overlap, E171 transmutation).  The splitting idea does not survive.")

# ---------------------------------------------------------------------------------------------------------------
R.section("C. 'Superexchange is the analogue of entanglement through a medium' (doc section 2.4)")
# ---------------------------------------------------------------------------------------------------------------
R("  J = 4 t^2/U with t falling as exp(-kappa d) with the bridge: J is exponentially small with distance (range ~ 0.1-0.4 nm) and is a LOCAL interaction mediated by orbital overlap.")
R("  A local mediated coupling gives classical-plus-quantum correlations with S <= 2 (CHSH) unless the spin state is entangled by construction; in E110 the measured Bell value S = 2.0747 +- 0.0033")
R(f"  is {(2.0747-2)/0.0033:.1f} sigma above the local bound 2.  Superexchange does not reach it.  Verdict: a nice illustration that action through an unexcited intermediary is routine, no help for non-locality.")

# ---------------------------------------------------------------------------------------------------------------
R.section("D. Born-Oppenheimer as a template: adiabatic separation of fast medium and slow matter")
# ---------------------------------------------------------------------------------------------------------------
kappa = (sc.m_e / sc.m_p) ** 0.25
R(f"  In molecules the expansion parameter is kappa = (m_e/M)^(1/4) = {kappa:.3f} (BO correction ~ kappa^2 = {kappa**2:.3f} of the electronic energy scale in the worst case; typically 1e-4 of E).")
v_typ = 30e3          # Earth's orbital speed
v_ns = 0.0615 * sc.c  # Mercury? no: use binary pulsar relative speed ~ 1e-3 c
for name, v in (("Earth around the Sun", 29.8e3), ("Mercury", 47.9e3), ("double pulsar", 0.00065 * sc.c * 1.0), ("neutron-star merger at contact", 0.3 * sc.c)):
    R(f"    medium-versus-matter ratio v/c for {name:32s}: {v/sc.c:.2e}  -> post-Newtonian corrections ~ (v/c)^2 = {(v/sc.c)**2:.1e}")
R("  In the medium picture gravity's texture waves are the FAST degree of freedom (speed c) and matter the slow one (v << c): the static potentials and post-Newtonian terms are the")
R("  'Born-Oppenheimer' part, the radiation of gravitational waves is the 'non-adiabatic' part (the coupling between surfaces).  This is a structural analogy that matches")
R("  the established expansion, not a new prediction: both expansions are in the small ratio of timescales, and non-adiabatic transitions correspond to radiation.")

# ---------------------------------------------------------------------------------------------------------------
R.section("E. The other analogies, judged against what the project already knows")
# ---------------------------------------------------------------------------------------------------------------
table = [
    ("Polaron -> mass from self-trapping",
     "Real physics; the weak-coupling mass shift m*/m = 1/(1-alpha/6) is the LLP estimate and fails beyond alpha ~ 3; strong coupling (Pekar) gives m* ~ 0.023 alpha^4.",
     "A self-trapped wave obeys the wall M c R >= ~2 hbar c unless a symmetry protects its lightness (E271); the QED self-energy is a polaron-like dressing and stays at 0.1% of m (E261).",
     "survives as the bag/soliton family (E190-E193): right for protons, not for leptons"),
    ("Aromatic ring (4n+2) -> protected loops",
     "Huckel levels E_k = 2t cos(2 pi k/N); closed shell for 4n+2, flux shifts the rule (Mobius 4n).",
     "A ring has O(1) level ratios; an even ring with any hopping or flux cannot give 1:207:3477 (E173); a ring for neutrinos is allowed (E272).",
     "ring survives only for neutrinos"),
    ("Conical intersection -> spin-1/2 phase",
     "Berry phase pi for a real two-level Hamiltonian around a degeneracy; the NUCLEAR wavefunction changes sign (Longuet-Higgins).",
     "Gives a sign flip in a parameter space, not an independent spin-1/2 particle; the project already has fermions from a qubit ring (E170) and a spinor medium fits the neutron 4 pi test (E110).",
     "consistent, adds nothing"),
    ("Jahn-Teller -> a medium deforms around energy",
     "Exact theorem for non-linear molecules, except Kramers pairs: time reversal protects the electron's two spin states in zero field.",
     "The Kramers protection is exactly the exactness chemistry needs for g = 2 (r320); it also needs the medium to be time-reversal invariant for the electron (eEDM < 4.1e-30 e cm, r321).",
     "useful: turns into a constraint (T-invariance)"),
    ("Debye screening -> Yukawa forces from a compressible medium",
     "phi = q e^(-r/lambda_D)/(4 pi eps r); lambda_D = sqrt(eps kT/(2 N_A e^2 I)).",
     "A real compressible medium does screen massless modes unless a gauge symmetry protects them (E55: conserved fluid cannot make long-range gravity); light needs to be an exact gauge wave (E71).",
     "already accounted for"),
    ("Belousov-Zhabotinsky / Turing -> emergent clocks, patterns",
     "Dissipative reaction-diffusion; needs far-from-equilibrium driving.",
     "The medium's clock is the lapse; E230-E235 show time recovers from change alone without a dissipative driver.",
     "illustration only"),
    ("Electroweak parity violation in chiral molecules",
     "Predicted 1e-17..1e-20 hartree (1e-12 J/mol), not yet measured in a molecule [typed].",
     "Tests the electron-nucleus weak neutral current: standard model, no medium content; the medium has no parity-odd structure either way.",
     "irrelevant to the medium"),
    ("Radical-pair magnetoreception -> coherence survives in warm matter",
     "Real: spin coherence of order microseconds in biology.",
     "Says nothing about a medium; relevant only to decoherence arguments about quantum biology.",
     "irrelevant to the medium"),
]
for name, fact, test, verdict in table:
    R(f"  * {name}")
    R(f"      chemistry: {fact}")
    R(f"      test: {test}")
    R(f"      verdict: {verdict}")

R("")
R("  Summary: of nine mappings, one is a clean physical constraint (Kramers/Jahn-Teller: exact g = 2 needs T-invariance), two are structural matches to the established expansion or to earlier results")
R("  (Born-Oppenheimer, the bag), four fail a number (dispersion, ligand-field, superexchange for non-locality, polaron for leptons), two are irrelevant (parity violation, radical pairs).")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

style(plt)
fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.3))
els = [r[0] for r in rows]
ax[0].bar(range(len(rows)), [math.log10(r[3]) for r in rows], color=S1)
ax[0].set_xticks(range(len(rows)))
ax[0].set_xticklabels(els)
ax[0].set_ylabel("log10 of (dispersion / gravity) at 1 nm")
ax[0].set_title("Dispersion beats gravity by 1e27 to 1e30 at 1 nm")
ax[1].bar(range(len(rows)), [r[4] for r in rows], color=S2)
ax[1].set_xticks(range(len(rows)))
ax[1].set_xticklabels(els)
ax[1].set_yscale("log")
ax[1].set_ylabel("C6 / m^2 (hartree bohr^6 per u^2)")
ax[1].set_title("It is not universal: per mass^2 it varies by x400")
fig.tight_layout()
save_fig(fig, NAME, "overview")
R.save()
