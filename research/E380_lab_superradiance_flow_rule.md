# E380: Can a lab superradiance experiment test the medium's flow rule? (r385)

*Date: 2026-12-15. Standalone entry. Script: [r385_superradiance_flow_rule.py](r385_superradiance_flow_rule.py), output: results/r385_superradiance_flow_rule.txt. Lead 3 of E354.*

## Short answer (plain words)

**No, not the flow rule.** A lab drain tests how waves behave on a given flow. It does not test the law that decides what the flow is. Our flow rule is a law of the second kind. The two only meet if a lab could be built with the flow-rule profile, and then the lab is just testing that waves follow the wave equation, which is already established. Verdict: no distinctive test. What the experiments do give is a method and a precision bar.

## What the experiments actually show (searched 2026-12-15)

- **Torres et al. 2017 (Nat. Phys., arXiv 1612.06180):** water draining through a 4 cm hole, depth 6.25 cm, waves 2.9 to 4.1 Hz. Biggest amplification 20% at 3.70 Hz; at 3.70 Hz amplitude reflection R = 1.10 +/- 0.06 (m=1) and 1.15 +/- 0.09 (m=2). The model is a draining bathtub vortex with the standard dispersion relation. Without the vortex, R < 1.
- **Cromb et al. 2020 (Nat. Phys.):** sound through a rotating absorbing foam disk, about 60 Hz, up to 30% amplification once the Zel'dovich condition holds. Classical only; the black-hole link is motivation.
- **Svancara et al. 2024 (Nature) and the black-hole-bomb follow-up (arXiv 2609.05595):** a giant quantum vortex in superfluid He-4 at 1.7 K. Drain 10 mm, container 74.6 mm. A rotating m=1 sloshing wave at 3.47 Hz grows at 0.081 per second then saturates at 3.06 mm. This is the first lab "black-hole bomb": waves trapped by a wall and amplified each round trip. The page gives growth rate and saturation, not a reflectivity.
- Polariton fluids: only multiply-charged vortex states are cited there, no superradiance measurement that I found.

All of it confirms standard physics (wave action on a rotating flow with an ergoregion). None of it has a term for our medium.

## What the flow rule says that a lab fluid does not

From E150/E55: the medium's flow is not a free fluid variable. It obeys constraints (Gauss law div F = 8 pi G rho, momentum law) and a vanishing (sink) term, with c_s = c outside matter. In vacuum this is exactly Kerr in flat-slice form: an inflow with r v^2 = 2GM and frame dragging that falls like 1/r^3. E55 proves a conserved steady fluid cannot do that. A lab drain is a conserved fluid (2D: v ~ 1/r, swirl ~ 1/r).

But the wave equation on a given flow is the same in both: (d_t + div v)(d_t + v.grad) Phi = c^2 lap Phi (lapse 1). So the amplification is a function of the profile only. The flow rule enters only through which profile you get.

## Computation (r385, 2+1 D, c = 1, horizon radius 1)

Two profiles, same wave equation, flows switched off smoothly between r = 40 and 80:
- lab: v_r = -1/r, swirl Omega = Omega_h / r^2 (conserved 2D drain)
- flow-rule shape: v_r = -r^(-1/2), Omega = Omega_h / r^3 (Kepler river plus frame dragging)

Maximum gain (power), best m = 1:

| Omega_h | lab drain | flow-rule shape |
|---|---|---|
| 0.5 | 5.1% | 6.1% |
| 1.0 | 21.2% | 30.9% |
| 2.0 | 50% | 61% |
| 4.0 | 75% | 80% |

Checks: with no rotation the gain is negative (absorption, -14% to -99%), as it must be. Gain reaches about 1 only inside the superradiant window w < m Omega_h.

In amplitude (what Torres quote): for Omega_h = 1, R = 1.10 (lab) against 1.14 (flow-rule shape); Omega_h = 0.7: 1.05 vs 1.07; Omega_h = 1.5: 1.17 vs 1.22.

So the flow-rule profile gives about 4 to 5 points more amplitude at the same horizon spin. That is smaller than Torres's own error (+/-0.06 to 0.09). Today's data cannot see it.

## What a lab would need

1. Build a flow with the flow-rule profile (r v^2 fixed, swirl 1/r^3, constant wave speed). A real drain gives 1/r. It would need a shaped nozzle or active pumping, i.e. the experimenter sets the profile.
2. Measure the amplitude to better than about 1% over several m and frequencies.
3. Even then, agreement with the model would show only that waves follow the wave equation on that profile. It would say nothing about whether gravity's flow obeys our constraints.

## What would be distinctive (and not lab-reachable)

- Real gravity being exactly Kerr: superradiance of black holes, which in GR is up to 0.4% (scalar), 4.4% (EM), 138% (gravitational) at maximal spin (standard published numbers, not recomputed here). The flow rule gives the same, because it is GR in medium words. No difference from GR is predicted.
- The sink term: a lab could mimic a drain, but the sink of the medium is not matter leaving the lab. No handle there.

## Verdict

- Lab analogue superradiance cannot test the flow rule. It tests kinematics that every medium shares.
- It cannot tell A from B either.
- Useful by-products: (a) a precision bar (about 1% amplitude) for any claim that depends on profile shape; (b) the black-hole-bomb saturation result as a method reference for any trapped, amplified mode idea; (c) an upper-level reminder that analogue results should never be quoted as support for the theory.
- Honest caveat: the toy is 2+1 D with a scalar and no dispersion, so the numbers are shape sensitivity only, not predictions for a real experiment. Real water waves have dispersion and variable depth (Torres modelled h(r) = h0(1 - r_a^2/r^2)).

Sources: arxiv.org/pdf/1612.06180 ; ar5iv.arxiv.org/html/2005.03760 ; arxiv.org/html/2609.05595.
