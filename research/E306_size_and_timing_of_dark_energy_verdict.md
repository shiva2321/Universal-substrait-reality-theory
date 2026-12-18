# E306 — Verdict: the size match is the age of the universe squared, not evidence for grain counting; no rule keeps the size and fixes the timing

*2026-12-14 · summary entry of the thread "Test why grain counting fits dark energy" · uses E300 (r305), E301 (r306), E302 (r307), E303 (r308), E304 (r309), E305 (r310, r311); scoreboard figure r312 (`figures/r312_size_and_timing_scoreboard_overview.png`) · block E300–E309 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question (Shivam, via the coordinator)
"Why grain counting gets dark energy's size right. Test whether it's real or luck (is it equivalent to the coincidence problem, just H₀² restated, a look-elsewhere effect?), and whether any rule also fixes its timing: an averaged or non-local (whole-history) Λ, a unimodular-style constraint, Bohmian/foliation ideas (Dürr et al., arXiv:1307.1714). Concrete fits to supernovae + DESI + nucleosynthesis/CMB."

## Plain summary
**1. Is the size match real or luck? Both, in separate parts.**
- **Real (and not luck):** the 122 orders of magnitude. Λ in Planck units is (Planck length / size of the universe)² times a number of order one, and the universe is 8 × 10⁶⁰ Planck lengths across. Any cosmic length gives this (Hubble radius, horizon, V^(1/4)), so it is shared by every horizon-type rule and by plain "Λ ~ H₀²". The counting picture *does* remove the "why 10⁻¹²²" question, as does any rule tied to the cosmic size. [E300]
- **Not a precision match:** the "17 %" of E255 is an accident of using the universe with Λ = 0 for V. With the real history V = 6.4 × 10²⁴² Planck 4-volumes, 1/√V = 3.95 × 10⁻¹²², and **Λ_obs √V = 0.72**; other natural volumes give 4 to 23; the coefficient in front is only fixed to a factor 25 (8π). The observed size sits inside the natural range at 45 % of its logarithmic width. [E300]
- **Not independent of the coincidence problem:** Λ √V = 3 Ω_Λ × [H² √V] exactly, and the bracket is 0.12 to 0.35 at all times. "Λ √V of order 1" **is** "Ω_Λ of order 1 today". For a Λ that does not move the match is one crossing, within a factor 2 for 0.83 to 1.77 of today's age; a randomly timed observer sees it with probability 8 to 16 % (factor 2) or 13 to 27 % (factor 3). [E300, E301]
- **Look-elsewhere:** 5 of 96 natural formulas Λ = k/L² land within 17 % (22 % within a factor 2). The size is worth **0 bits against other horizon rules, about 0 against anthropic selection, 0.8 to 4.4 bits against a log-uniform null of 10 to 122 decades.** [E301]

**2. Is there a rule that keeps the size and fixes the timing? No, in all the families tested.**
- **A rule from the past and Planck units alone** (1/√V, delayed, averaged, whole-past, the particle horizon) has a fixed share per era (proved), and carries 0.93 to 0.99 of the energy at nucleosynthesis and recombination when it carries 0.685 today (limits 0.05 and 0.0087). The data allow at most about 1 % of the dark energy to follow such a rule; **measured: the 1/√V-following piece of Λ is ≤ 0.27 % (α ≤ 0.002)**. [E302, E303]
- **A rule with a second ingredient escapes the theorem and fails the data or gives up the size.** Future event horizon (HDE): quiet early by construction, Δχ² = +62 against ΛCDM with the Planck matter density (+2.4 without it, which would put Ω_m h² 12σ off); Ricci: fails the CMB limit and the fit; finite comoving volume or foliation count: fixes the early universe, size needs a universe at most 1.6 times the observable radius, but about one random history in 10⁷ fits the late data. [E303, E305]
- **A frozen constant or a whole-history average gets the timing exactly right** (it is ΛCDM; w = −1) **and moves the size problem to an epoch:** the freezing time has to be about t₀ (0.23 to 17 t₀ for natural coefficients); a sequestering-type average needs the history to end within about one present age (a 100 Gyr collapse gives Λ 10³ too small by that rule, no collapse modelled). Averaging B's zero-mean noise over the whole history gives zero. [E304]
- **The structural reason** [proved + computed]: a Λ with no free constant that depends only on the past has a fixed share; a Λ steady to 30 % over z < 1.5 has a share that grows as matter dilutes. So a steady Λ always needs an integration constant, the future, or a second scale, and then **the size is that constant's amplitude, an input**. This is the E252 no-go with its escapes listed.

**3. What this does to the earlier verdicts.**
- E255 said "B's Λ is an input; the √N size is the one success". Corrected: the size is **the cosmic age squared**, an order-of-magnitude statement shared by all horizon rules; the factor of order 1 and the "why now" are the coincidence problem. B's honest status on dark energy is unchanged (not ruled out, not preferred) and the "one success" is now a smaller one.
- A and B: both keep Λ as an input. The **counting** matters: a light-cone count reproduces the size with a natural coefficient; a foliation count of the whole universe does not unless the universe is compact and small. That is a mild point for the causal patch, not against A (A can take Λ as an input).
- What remains testable: the ripple bound (zero-mean noise α ≲ 0.03, E253), the coherent-piece bound (α ≤ 0.002, new), and, for HDE-type rules, w₀ ≈ −1.1.

## Scoreboard
| rule | timing | size | verdict |
|---|---|---|---|
| Λ = α N/√V (B simple) | wrong (fixed share 0.96 early; Δχ² ~ 10³) | counts | ruled out (E252) |
| any causal scale-free rule | fixed share | counts | ruled out (E302) |
| + matter/collapsed/a²/late switch | quiet early; late fails < 7 × 10⁻⁸ | counts | ruled out (E253) |
| foliation count, noise | quiet early; late ~1 × 10⁻⁷ per history | small universe only | ruled out in practice (E305) |
| foliation count, mean field | Δχ² +2117 | – | ruled out (E305) |
| HDE-future | Δχ² +62 (Planck ω_m prior) | c² × horizon, Ω_Λ input | disfavoured (E303) |
| Ricci | fails CMB | – | ruled out (E303) |
| frozen constant (unimodular) | exact | epoch ≈ t₀ input | not excluded, adds nothing (E304) |
| whole-history average (sequestering) | exact (w = −1) | needs end ≲ 1 t₀ | not derived; predicts a collapse (E304) |
| constant + ripple | exact | input | passes (E253) |

## Status of claims
[proved] unit-free Λ√V, the identity with Ω_Λ, the fixed-share theorem, the zero of the whole-history noise average. [computed] every number (r305 to r311, figure r312). [typed from literature] Planck 2018, DESI DR2, early limits; Λ = ¼⟨T⟩ and the 100 Gyr remark from arXiv:1309.6562 (read through a partial web fetch). [recalled] the anthropic density per decade; the big rip of HDE with c < 1.
**Limits of the whole round:** background-level tests only; Pantheon+ with diagonal errors (pass rates and Δχ² are lower bounds for the covariance case); the CMB reduced to ω_m and θ*; the HDE-future rejection depends on the CMB matter density as stated; the collapse in the sequestering average is not modelled; the "natural" lists and priors are mine (E301). **Not done:** other global-constraint closures (Ahmed–Sorkin HCEq, AccEq), perturbations, the full CMB spectrum, a self-consistent collapsing future.

## Reading in one line
The size of dark energy is "the universe is old" in Planck units: real, shared by every horizon rule, and the same fact as the coincidence problem. The timing is not explained by any of the ten rules tried; the only rules that fit it are a constant (Λ as an input) or a constant with a small ripple.
