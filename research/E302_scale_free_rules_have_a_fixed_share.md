# E302 — Any dark-energy rule built from the past history and Planck units alone has a fixed share per era; only an integration constant, the future or a second scale escapes

*2026-12-14 · thread "Test why grain counting fits dark energy" · script r307 (`research/r307_scale_free_rules_have_fixed_share.py`) · results `results/r307_scale_free_rules_have_fixed_share.txt`, figure `figures/r307_scale_free_rules_have_fixed_share_overview.png` · block E300–E309 · standalone entry, not yet merged into LAB_NOTEBOOK.md*

## Question
E252 proved that Λ = α S/V has a fixed share of the energy in each era. Does that hold for any rule built from the past and Planck units (averaged, delayed, whole-history), and what does a rule need in order to escape?

## Plain summary
- **Statement.** Let Λ(t) be a functional of the past expansion history only, with no free integration constant, using no scale except the clock itself (so Λ → Λ/s² when t → s t). In a power-law era a ∝ tⁿ the history is self-similar, so Λ t² is a number and **Ω_Λ = Λ/3H² is constant in that era**, whatever the delay, the average or the coupling. This includes 1/√V, delayed versions, running averages, and the particle-horizon rule.
- **Check.** Four rules were tuned so that Ω_Λ(today) = 0.685 and read off at earlier epochs. For the mean-field 1/√V the coupling is α = 0.363, and the radiation-era fixed point 2.725 α = 0.99 and matter-era fixed point 1.812 α = 0.66 are approached slowly. The shares are:

| rule (tuned to Ω_Λ today = 0.685) | coupling | BBN freeze-out | BBN deuterium | a = 10⁻⁶ | CMB epoch | a = 0.01 | a = 0.1 | z = 1 |
|---|---|---|---|---|---|---|---|---|
| 1/√V, mean field | 0.363 | 0.94 | 0.96 | 0.98 | 0.96 | 0.86 | 0.73 | 0.69 |
| same, delayed to t/2 | 0.091 | 0.95 | 0.97 | 0.98 | 0.97 | 0.87 | 0.73 | 0.69 |
| same, mean over [t/2, t] | 0.184 | 0.94 | 0.97 | 0.98 | 0.97 | 0.86 | 0.73 | 0.69 |
| particle-horizon ρ = c²/R_p² | 1.13 | 0.93 | 0.97 | 0.99 | 0.99 | 0.97 | 0.89 | 0.75 |

  Limits (E250): 0.05 at nucleosynthesis, 0.0087 (loose) or 0.0036 (tight) at the CMB epoch, 0.02 at z < 50. **Every rule of this class carries 0.93 to 0.99 of the energy at nucleosynthesis and at recombination when it carries 0.685 today** (E254 had 0.97 for the √V rule).
- **What the data allow for a fixed-share piece.** At most 0.0087 at the CMB epoch, against 0.685 needed today. A rule of this class can supply at most about 1 % of the dark energy; the other 99 % needs a second ingredient (r308 measures the V-following piece as ≤ 0.3 % of Λ).
- **Four ways out, each a new ingredient:** (a) the amount of matter (Ω_Λ tied to ρ_m/ρ_r: E253's matter and collapsed-fraction variants, Ricci-type rules); (b) the future (ρ_Λ from the future event horizon, which has a late scale, the de Sitter horizon; r308); (c) an integration constant (a differential rule, unimodular Λ, a global constraint; the size is then the amplitude of a free mode; r308, r309); (d) a finite comoving volume of the universe or the foliation (r310).

## Why the escape routes are the whole list
A rule with no integration constant gives a unique Λ(t) from the history, hence the fixed share. A solution family has a free member, and the free member is a second scale: it sets *when* Λ turns on, and then **the size is an input (the amplitude), not a count**. A rule that uses the future (the event horizon) has the time of Λ domination as its second scale. A matter-coupled rule has a_eq. A foliation count has the comoving volume Vc. There is no fifth option inside "Planck units + the past".

## Status of claims
[proved] the scale-covariance argument (dimensional analysis in a power-law era; the E252 constants are its instance for 1/√V). [computed] the table (r307, explicit forward integration, 60 steps per e-fold from a = 10⁻¹², V from the actual expansion, bisection on the coupling to Ω_Λ(today) = 0.685). The approach to the fixed point is slow when the share is near 1 (so the printed shares are not yet exactly the fixed points).
**Limits:** deterministic (mean-field) versions; the noise version is E252/E253; the early-universe limits are applied to the share at an epoch.
