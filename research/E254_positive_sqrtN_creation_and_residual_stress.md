# E254 — Shivam's three dark-energy ideas for B: keep √N positive, steady grain creation, residual stress with p = −ρ

*2026-12-14 · thread "Build a dark-energy model for version B" · script r259 (`research/r259_positive_lambda_and_creation.py`; with `--mc` it also builds `lam_bench_abs.py`) · results `results/r259_positive_lambda_and_creation.txt`, figure `figures/r259_positive_lambda_and_creation_overview.png` · block E250–E259 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question (Shivam, 2026-12-14)
From the brainstorm: (1) Could the sea's drain-and-flow dynamics bias the √N fluctuation so that it stays positive? (2) Could a steady, tiny nucleation of new grains in voids give a Λ-like push? (3) Could the residual stress of a random packing give p = −ρ? And from his section 1: if grains are elementary events and only density and link statistics matter, what does that say about Λ?

## Plain summary
- **You are right about the size.** Counting Planck-sized events in the past light cone gives V ≈ 1.7 × 10²⁴³ four-volumes today, so 1/√V = 2.4 × 10⁻¹²² (in Planck units); the observed Λ is 2.8 × 10⁻¹²². That is the same order, with no tuning. This is Sorkin's everpresent-Λ estimate and it is the real selling point of B. The trouble is not the size but **when**: the same rule gives the same share at nucleosynthesis.
- **(1) Keeping it positive does not help, it makes things worse.** Two ways, both tested:
  - *Positive size, no noise*, Λ = α/√V: Ω_Λ is flat in each era (0.555 at nucleosynthesis, 0.43 at recombination, 0.37 today for α = 0.2). The α that gives 0.685 today (0.37) gives **0.97 at nucleosynthesis and 0.99 at a = 10⁻⁵**: the universe would be dark-energy dominated from the start. The early limit is 39 to 274 times smaller than that. [computed, full feedback]
  - *Keep the noise, drop its sign*, Λ = α|S|/V: **worse than signed noise.** No history of 8 × 10⁶ passes both early windows at any α from 0.03 to 0.25 (L1 < 3.8 × 10⁻⁷), against 7 × 10⁻³ to 1 × 10⁻⁶ for signed noise at α = 0.15 to 0.25. [computed]
  Why: the early limits constrain |Ω|, so a positive Λ is no safer than a negative one; and the early tests *average* H over the nucleosynthesis and sound-horizon windows, where signed noise cancels itself but positive noise cannot.
- **(2) A steady creation of matter in the voids gives a Λ-like push, but only with the rate put in by hand, and it fits the data worse.** A constant creation rate Γ per volume (cold matter, adiabatic creation pressure) approaches a de Sitter state, passes the early universe trivially (Γ/(3Hρ) is 10⁻⁴⁸ at nucleosynthesis), but is **Δχ² = +75** worse than flat ΛCDM on supernovae + DESI (two parameters against one). A creation rate proportional to H is exactly ΛCDM [proved; check Δχ² = 0.00]. In both cases the energy created per Hubble time per volume is about ρ_Λ, which is 10⁻¹²² of Planck: an input. In B, the sprinkling already creates grains at the rate that keeps their density at one per Planck 4-volume (the mean cancels, only the √N fluctuation is left). Extra creation is something new.
- **(3) Residual stress and p = −ρ: B gets the sign for free, A does not, and neither gets the size.** w = −1 means the energy density does not change when the volume does. A stretched solid or a string or membrane network has w = −1/3 or −2/3; a random packing frozen in a rest frame (A) has no reason to be −1. In B the sprinkling is Lorentz invariant (Bombelli–Henson–Sorkin 2009), so any average stress tensor is ∝ g_μν and w = −1 exactly [proved, given Lorentz invariance of the mean]. The size of a packing's residual stress is Planck-scale (10¹²³ too big); removing it needs a self-tuning vacuum (E200, which leaves a dust-like remainder) or B's own mean-cancelling √N mechanism.
- **Your section 1** ("grains are elementary events; only density and link statistics matter") **is the reason for E252's no-go**: if only counts are available, the only scale is V, and Λ built from V alone has the same share in the whole radiation era. A second scale has to come from matter or structure (tested in E253: it quiets the early universe but then the late supernova data fail).
- **Bottom line for the three ideas:** none produces a Λ that is small early, steady late, and not an input. They do sharpen where B's dark energy stands: the **size** is a real success of the idea, the **time dependence** is a failure.

## 1a. Λ = α/√V (always positive, no noise) [computed, deterministic, full feedback]
Same background integrator as r255, started at a = 10⁻¹³ so that the starting V is forgotten by nucleosynthesis.

| α | Ω_Λ at a = 10⁻⁹ | at 10⁻⁵ | at 10⁻³ | at 0.01 | today |
|---|---|---|---|---|---|
| 0.002 | 0.0056 | 0.0055 | 0.0042 | 0.0037 | 0.0037 |
| 0.02 | 0.055 | 0.055 | 0.042 | 0.038 | 0.037 |
| 0.1 | 0.278 | 0.275 | 0.212 | 0.188 | 0.184 |
| 0.2 | 0.555 | 0.551 | 0.433 | 0.378 | 0.368 |
| 0.3 | 0.831 | 0.830 | 0.688 | 0.582 | 0.552 |
| 0.4 | 0.991 | 0.999 | 0.999 | 0.997 | 0.932 |

The ratio today / nucleosynthesis is 0.66 for every small α: the same factor as the noise model's era amplitudes (E252). α = 0.367 gives Ω_Λ = 0.685 today and 0.97 at nucleosynthesis. (With the *standard-history* V, 1.7 × 10²⁴³ Planck volumes, α = 1 gives the observed Λ; in the self-consistent solution V is itself changed by Λ, which is why the α that fits is 0.37 and not 1.2. Both say α is a number of order one, which is the success.) The shape in time fails the early limit by a factor of about 40 (nucleosynthesis, averaged) to 270 (CMB, tight).

## 1b. Λ = α|S|/V (noise kept, sign removed) [computed, Monte Carlo through the E253 engine]
Same engine as E253, with Λ = α|S|/V in every step (`lam_bench_abs.py` is `lam_bench.py` with that one line changed in 6 places). 8 × 10⁶ early histories per α, full feedback, exit as soon as both windows have failed.

| α | histories | pass both early windows (L1) | signed noise (E250) |
|---|---|---|---|
| 0.03 | 8 × 10⁶ | none (< 3.8 × 10⁻⁷) | |
| 0.06 | 8 × 10⁶ | none | |
| 0.10 | 8 × 10⁶ | none | |
| 0.15 | 8 × 10⁶ | none | 7.4 × 10⁻³ |
| 0.25 | 8 × 10⁶ | none | 1.2 × 10⁻⁶ |

So the late part was never reached. The reason is in the averages: the nucleosynthesis test uses the window average of H/H_std and the CMB test a sound-horizon-weighted average. Signed noise flickers around zero for about 10 to 20 coherence times and the average cancels; positive noise never cancels, so |N| itself must stay small through the whole window. Rough estimate [guess]: that needs α ≲ 0.003, where today's Ω_Λ would be about 0.005.

## 2. Steady creation of matter in the voids [computed]
Model: dρ/dt = Γ − 3Hρ (units H₀ = 1, 8πG/3 = 1), H² = ρ + radiation, creation pressure p_c = −Γ/(3H) so that energy is conserved. Fit to the 1580 Pantheon+ supernovae and the 13 DESI DR2 BAO numbers (E252's test; the reference, best flat ΛCDM, has χ² = 711.2).
- Late-time attractor: de Sitter with Γ = 3H_sρ_s. Dust without creation: Δχ² = +2098.
- Check of the machinery: creation proportional to H, Γ/H = 3 × 0.693, initial matter 0.307: Δχ² = 0.00 against the best flat ΛCDM (as proved: that is the ΛCDM equation).
- **Constant Γ**, best fit over (initial matter, Γ): **Δχ² = +74.7** (two parameters against ΛCDM's one). A broad degenerate valley, e.g. (0.34, 2.60) and (0.36, 2.84), gives the same value.
- Early universe: Γ/(3Hρ) = 1 × 10⁻⁴⁸ at nucleosynthesis, 1 × 10⁻¹³ at recombination. Nothing to see.
- Size: the energy created per Hubble time per volume is about ρ_Λ = 10⁻¹²² of Planck density. An input.
- A caution on wording: "grains created in voids" and "matter created in voids" are different. If the *grains* (the medium) are created at a steady rate per volume so that their density stays fixed as space expands, that is what the causal-set sprinkling already does, and the mean of that creation gives no push (only its √N fluctuation does, in the everpresent-Λ idea). Extra creation would be new physics with a new constant.

## 3. Residual stress and p = −ρ [algebra]
- Work done by a medium: dE = −p dV. If E = ρV with ρ constant in V, then p = −ρ. A stretched solid with tension τ per area: ρ depends on stretch, w = −1/3 (strings), −2/3 (membranes).
- Version B: the sprinkling is statistically Lorentz invariant, so ⟨T_μν⟩ ∝ g_μν. Then w = −1 by symmetry. [proved, given invariance of the mean; invariance theorem: Bombelli, Henson, Sorkin 2009, established]
- Version A: a rest frame exists; the residual stress need not be isotropic or have ρ = −p. So w = −1 is a tuning for A.
- Size: a random packing's residual stress is Planck-scale, 10¹²³ too big. The self-tuning vacuum of E200 removes it if the medium sits at zero pressure, and the leftover then behaves like dust (E200).

## Honest bottom line and what it changes
- Dark energy is **not** a tie-breaker between A and B any more: for A, Λ is an input; for B, the √N mechanism has the right size but the wrong time dependence, so B's Λ is also an input (plus a small ripple).
- B keeps its other advantages (one light cone by symmetry, E80; a wide window instead of a tuned ratio for waves, E181).
- The three ideas, in the order of how much they add: (3) gives B a real, small plus (w = −1 by symmetry); (2) is ΛCDM with an extra constant, no plus; (1) is excluded.

## Status of claims
[computed] 1a (deterministic, full feedback), 1b, 2 (script r259; the steady-creation fit uses the same SN + BAO data as E252). [proved] the era constant ratio 0.66, Γ ∝ H equals ΛCDM, w = −1 for a Lorentz-invariant mean. [established] Bombelli–Henson–Sorkin invariance, the 1/√V size estimate (Sorkin). [guess] none of the statements about A's random packing beyond "no reason for w = −1" (not simulated).
Limits: background only; the creation model uses cold matter with adiabatic creation pressure (other creation prescriptions, such as non-adiabatic, would change the fit but not the size of the input); Pantheon+ diagonal errors.
