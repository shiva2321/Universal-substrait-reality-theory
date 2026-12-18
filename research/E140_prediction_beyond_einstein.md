# E140 — Is there one measurable prediction where the substrate differs from Einstein?

*2026-12-13 · scripts `r145_prediction_beyond_einstein.py`, `r146_everpresent_lambda.py` · results in `results/r145_*.txt`, `results/r146_*.txt` · figures `figures/r145_*_overview.png`, `figures/r146_*_overview.png` · standalone entry (not yet merged into LAB_NOTEBOOK.md)*

## Question (Shivam, step 1 of the four next steps)
"Find one new prediction where the medium and Einstein disagree, and that we could actually measure." Be concrete, and say so honestly if every effect is too small to see.

## Plain summary
- **Most effects are far too small.** Seven of the nine candidates miss current instruments by between 14 and 95 orders of magnitude, because the grain of space is about 10⁻³⁵ m.
- **One test is sharp, and it already bites.** If space is a grainy medium with a rest frame, light and electrons travel very slightly slower at extreme energy. The effect is tiny, but it moves the *threshold* at which a very energetic photon is destroyed by the cosmic microwave background. Above about 10¹⁸ eV the universe would become **transparent** to such photons, where in Einstein's theory it is opaque beyond a few Mpc.
  - The Pierre Auger Observatory has looked for these photons. *If* the highest-energy cosmic rays include some protons, its null result rules out the rest-frame substrate at Jacobson's grain size, by a factor of about 40.
  - If those cosmic rays are all heavy nuclei, the test is open. AugerPrime and GRAND will settle it.
- **The other substrate gives a different prediction.** A substrate of points scattered at random in spacetime has no rest frame, so it makes no photon prediction. It predicts instead that **dark energy is not constant, but wanders**. That is a real "beyond Einstein" prediction, and DESI 2025 does hint that dark energy changes. In our simulation, however, the simplest version wanders *too much*: only about 9 % of its histories are as steady as DESI sees. That is mild tension (about 1.5–2σ), not a kill.
- **So the two surviving pictures make opposite, checkable predictions.** One is about the highest-energy photons, the other about dark energy. Upcoming data can decide between them.

## Method
Each candidate was evaluated for both substrate options of THEORY_CURRENT.md:
- **(A) A spatial random substrate with a rest frame** (E57, E59). Its dispersion is 1 − ω/ck = β(ka)², with β = 0.0407 (r62), the same in every direction.
- **(B) A spacetime-random substrate (causal set)** (E80). It has no dispersion; its prediction is Sorkin's "everpresent Λ".

### P1 — Mapping the substrate onto the standard Lorentz-violation coefficient
Squaring the dispersion gives E² = p²c² + η₂ p⁴c⁴/E_P², with

  **η₂ = −2β (a/ℓ_P)²**, negative (subluminal) [proved, from the r62 dispersion].

Odd powers of k, and therefore birefringence, vanish for a parity-symmetric random substrate. At Jacobson's spacing a = 3.2 ℓ_P (E59, with N_s = 100 species), **η₂ = −0.83**: an O(1) coefficient at the Planck scale, not a tuned small one.

Caveats:
- β was measured for scalar waves. The photon's β on the cell complex (Maxwell via discrete exterior calculus) is still open [guess: same order].
- Dimension-4 Lorentz violation induced by loops is E80's separate problem. This test assumes it is absent.

### P2 — The threshold test (ultra-high-energy photons on the CMB)
Kinematics, derived in r145: the electron and positron share E at threshold, so

  ε_th(E) = m_e²/E + (η_e/4 − η_γ) E³/(4E_P²).

- In GR, ε_th falls as 1/E.
- In the substrate (η_e = η_γ = η < 0), the second term, (3/4)|η|E³/(4E_P²), *rises* as E³ and takes over above E_x = (16 m_e²E_P²/3|η|)^¼ ≈ 1.3×10¹⁷ eV.

The CMB attenuation length was computed with the Breit–Wheeler cross-section evaluated at s − Δ (Galaverni & Sigl 2008). As a GR check, it gives 7.1 kpc at 2.2 PeV (literature: about 8–10 kpc).

| E (eV) | GR / substrate B | A, a = 1 ℓ_P | A, a = 3.2 ℓ_P |
|---|---|---|---|
| 10¹⁸ | 0.34 Mpc | 0.23 Mpc | 2.7 Mpc |
| 3×10¹⁸ | 0.9 Mpc | 2.4×10⁴ Mpc | no absorption |
| 10¹⁹ | 2.5 Mpc | no absorption | no absorption |
| 10²⁰ | 20 Mpc | no absorption | no absorption |

These are CMB-only figures. In GR the radio background shortens the lengths above 10¹⁹ eV further, and the substrate's threshold shift removes that background even more easily.

**Bound.** Auger (JCAP 01 (2022) 023, arXiv:2112.06773) finds δ_γ,2 > −10⁻⁵⁸ eV⁻² at 5σ, **only in the scenario with a sub-dominant proton component above 10¹⁹ eV**.
- That gives |η_γ| < 0.0149. Auger let only the photon vary; with the electron sharing η, the equivalent bound is |η| < 0.020.
- The substrate predicts 0.83, which is **42× too large**. The allowed spacing is a < 0.49 ℓ_P, between 0.38 and 0.58 ℓ_P over β = 0.03–0.07.
- Jacobson's G would then allow at most about 2 field species, against roughly 100 in the Standard Model. **Conditional verdict: substrate (A) is ruled out if protons are present.**

Weaker bounds on the same coefficient:
- LHAASO time of flight (GRB 221009A, E_QG,2 > 6.9×10¹¹ GeV) is 1.6×10⁷ too weak; E57 found the same.
- Photon decay and vacuum Cherenkov (LHAASO Crab) need *superluminal* particles, so they are not triggered. The relative electron–photon mismatch allowed is about 4×10⁵.
- Auger's hadron bound (|η| < 0.15) applies to superluminal hadrons only.

### P3 — All candidates: log₁₀(predicted size / current sensitivity)

| Candidate | Substrate | log₁₀ ratio |
|---|---|---|
| UHE photon threshold (Auger, if protons present) | A | **+1.6** |
| Everpresent Λ: dark energy wanders (DESI, r146) | B | **+0.7** |
| Photon time of flight, quadratic (LHAASO GRB) | A | −14 |
| Direction-dependent G (pulsars) | A | −26 |
| Light-speed anisotropy (lab cavities) | A | −31 |
| LIGO noise from moving through frozen grain at 370 km/s (ASD 2×10⁻⁵² m/√Hz) | A | −32 |
| GW dispersion at 100 Hz | A | −66 |
| Density-cap correction to a 10 M☉ ringdown | A+B | −77 |
| Density-cap correction to the M87* shadow | A+B | −95 |

Not predictions, because they give no signal or depend on a free parameter:
- the preferred-frame couplings c₁₃, c₁₄ and c₂ (bounded in E60);
- black-hole echoes (the horizon is smooth, so there are none, which is what GR also says);
- the bounce of ~10²³ kg primordial black holes, which depends on whether such black holes exist;
- causal-set swerves (their rate is a free parameter);
- Planck-mass remnants.

### L — Everpresent Λ (r146)
**Model.** Λ = αS/V, where S is a Gaussian walk with Var S = V and V is the 4-volume of the causal past (ADGS 2004; Das, Nasiri & Yazdi 2023). The expansion follows the first Friedmann equation.

Results:
- **Size.** In the radiation era V = 0.2394 t⁴ exactly, so Ω_Λ ≈ 2.7α × (a unit Gaussian). Dark energy has the right order of magnitude with no tuned vacuum energy, because it is set by the count of substrate points.
- **Fragility.**
  - Landing on Ω_Λ = 0.65–0.72 is rare, about 10⁻⁴.
  - The fraction of histories that recollapse jumps from 0.1 % to 91 % between α = 0.1 and 0.2.
  - Evolving H with the second (Raychaudhuri) equation instead is unstable.
  - So the *amplitude* is not a sharp prediction.
- **Wandering, the robust part.** Its shape does not depend on α. For histories with Ω_Λ > 0.4 today:
  - dark energy at z = 1 was typically **2.3–2.6×** denser than today (dark energy fading, w > −1, the same direction DESI hints at);
  - only **6–9 %** of histories are within 30 % of constant, which is what DESI DR2 implies (ρ_DE(z = 1)/ρ_DE(0) = 1.02 for w₀ = −0.752, w_a = −0.86);
  - **verdict: disfavoured at about 1.5–2σ, not ruled out.** Smoother variants (Das et al.'s model 2, spatial variation of Λ, a memory kernel in S) would change this number.

## Status
- [computed] Mapping η₂ = −2β(a/ℓ_P)².
- [computed] Threshold kinematics and attenuation lengths.
- [measured] Auger, LHAASO and DESI bounds, as cited.
- **Ruled out (conditional on protons at ≥10¹⁹ eV):** a rest-frame grainy substrate at Jacobson's spacing, with photons dispersing like its scalar waves.
- **Open, testable within about 5–10 years:** the UHE photon flux and composition (AugerPrime, GRAND, IceCube-Gen2 radio), and dark-energy steadiness (DESI final, Euclid, Rubin).

## What it means for the theory
This is the first result that can separate the two surviving pictures of space with real data:
- **Rest-frame grain (A):** it predicts that photons above about 10¹⁸ eV cross the universe freely. It survives only if the highest-energy cosmic rays contain no protons.
- **Spacetime-random grain (B):** it predicts GR's photon physics exactly, but dark energy that changes on Hubble timescales. Its simplest version changes too fast for DESI, by about 1.5–2σ.

Together with E80, which says a rest frame needs tuning to 10⁻²³, the balance tilts further toward (B). B's sharpest remaining test is whether dark energy is steady.

## References
- Pierre Auger Collaboration, JCAP 01 (2022) 023, arXiv:2112.06773.
- LHAASO, PRL 133, 071501 (2024), arXiv:2402.06009.
- LHAASO Crab electrons, arXiv:2204.02956.
- Galaverni & Sigl, PRL 100, 021102 (2008).
- Jacobson, Liberati & Mattingly, Ann. Phys. 321, 150 (2006).
- Collins et al., PRL 93, 191301 (2004).
- Sorkin (1987, 1991).
- Ahmed, Dodelson, Greene & Sorkin, PRD 69, 103523 (2004).
- Das, Nasiri & Yazdi, arXiv:2304.03819.
- DESI DR2 Results II, arXiv:2503.14738 (Table V).
