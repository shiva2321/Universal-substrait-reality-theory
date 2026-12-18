<a id="e292"></a>
## E292 — Does the chiral protection survive a rough medium? Domain-wall fermions on a random background (2026-12-14)

*Standalone entry; block E290–E299 / r295–r304. Thread "Give the electron mass through coupling". Follows E290 and E291.*

**Question.** E290's zero mode is exact in a smooth, continuous medium. A real medium has a grain scale, and a lattice cannot hold a single exactly chiral fermion (Nielsen–Ninomiya). The standard cure is a domain-wall construction with Ls hidden layers whose chirality is exact only as Ls → ∞; the leftover chiral breaking is governed by the lowest modes of the Hermitian Wilson kernel (Golterman–Shamir 2003). How rough can the medium be at the grain scale before the exponential protection is lost, and how many layers does 10⁻²³ take?

**Method (r297).** L × L periodic grid, 2-component Dirac fermion, Wilson term r = 1, Shamir domain-wall operator with Ls layers, M5 = 1, m_f = 0. Background: a smooth flux of topological charge Q = 1 (one exact zero mode, Atiyah–Singer) plus link noise of two kinds: *phase* (Gaussian link angle, sd s_θ; plaquette-angle sd about 2s_θ) and *length* (log-normal link strength, sd s_len, a stand-in for random grain spacing). Observable: the smallest singular value of the domain-wall operator, from the Hermitian γ₅R·D (checked Hermitian to 0, so its |eigenvalues| are the singular values), measuring the residual chiral breaking of the Q = 1 mode. Also the lowest |λ_W| of the Wilson kernel H_W = γ₅(D_W − M5) (L = 12, 60 media per point) and the fraction of kernel modes near zero (L = 16, 40 media per point).

**Results (computed here).**
- **Checks.** Free field, M5 = 0.5 and 0.8: σ_min = 4.7×10⁻², 2.9×10⁻³, 1.8×10⁻⁴ and 1.5×10⁻³, 2.5×10⁻⁶, 3.9×10⁻⁹ against (1 − M5)^Ls = 6.3×10⁻², 3.9×10⁻³, 2.4×10⁻⁴ and 1.6×10⁻³, 2.6×10⁻⁶, 4.1×10⁻⁹ (Ls = 4, 8, 12). M5 = 1, Q = 0: σ_min < 5×10⁻¹⁵ (exact).
- **The exponential survives roughness, with a slower rate.** Rate ω per layer (σ_min ∝ e^(−ωLs)): clean flux 1.18; phase sd 0.1: 0.78; 0.2: 0.67; 0.3: 0.59; 0.5: 0.32; 0.8: 0.09 (σ_min saturates near 4×10⁻², no protection); length sd 0.3: 0.66; 0.6: 0.47. Layers for a residual 10⁻²³: 40 (clean), 61, 73, 84, 158 (phase 0.1 … 0.5), 76 and 110 (length 0.3, 0.6); about 580 at phase 0.8, where the fit is not trusted. (Six media per point; scatter about ±30 % in ω; L = 6 against 8 agree within a factor of 3 at fixed Ls.)
- **The Wilson-kernel gap.** Lowest |λ_W| (median): 0.98 clean; phase sd 0.1, 0.2, 0.3, 0.5, 0.8, 1.2: 0.89, 0.75, 0.58, 0.18, 0.013, 0.007; length sd 0.1, 0.3, 0.6, 1.0: 0.87, 0.65, 0.39, 0.165. The gap closes at a link-phase sd of about 0.8 rad (plaquette about 1.6 rad); length noise up to sd 1.0 keeps it open (no kernel mode below 0.1 in any medium).
- **Pockets.** Fraction of kernel modes with |λ_W| < 0.1: phase sd 0.5: 4.9×10⁻⁴; 0.65: 5.5×10⁻³; 0.8: 1.5×10⁻²; length sd up to 1.0: zero; 1.4: 6.7×10⁻³; 2.0: 3.2×10⁻². A fit to the three non-zero phase points, ln f = −1.9 − 1.42/sd², extrapolates to f = 10⁻⁶³ at sd 0.1 (a weak U(1): plaquette sd √(2πα) = 0.21 rad) and 6×10⁻¹⁷ at sd 0.2.

**Plain English.**
- **Roughness at the grain scale costs layers, and past a threshold it costs the protection.** A clean lattice needs about 40 hidden layers for a mass of 10⁻²³ of the wall scale, a medium with gauge-sized roughness 60 to 85, a strongly rough one 160 or more. If the roughness per link reaches about 0.8 rad, the exponential is lost altogether: the chiral breaking stays at a few per cent.
- **The 40 to 150 layers are the same number as E71's "l = 55".** In a rough medium it is not one number, it depends on the roughness.
- **A mass of 10⁻²³ needs pockets of lost protection to be rarer than 1 grain in 10²³.** An electron is spread over many grains and averages over the medium, so any region where the gap has closed would feed it a chiral-breaking mass of order one times its volume share (a guess, the standard picture of localised near-zero modes). The Gaussian-tail extrapolation puts the limit at a link-phase sd of about 0.17 (plaquette about 0.33 rad). A weak U(1) passes by a wide margin, a strongly coupled sector at the grain scale does not. Random link strength (random grain spacing) did not close the gap in this toy up to sd 1.0.

**What would change this verdict.** A medium with random *geometry* (Poisson or causal-set points, not a regular lattice with random link strengths), an overlap/Ginsparg–Wilson construction whose index is exact whatever the roughness, or a pocket fraction computed in 3+1 D. None is done.

**Caveats.** Two visible dimensions with a 2-component fermion, not 3+1 D; regular lattice with random links; Q = 1 flux with L = 6 (L = 8 spot checks); medians over six media; the "pocket fraction ≈ residual mass" reading and the Gaussian-tail extrapolation (three non-zero points) are guesses; the Aoki-phase location depends on r and M5.

**Status:** construction **checked**; rates, gaps and pocket fractions **computed here (r297)**. Verdict: **the protection survives moderate roughness at a cost of layers, fails near 0.8 rad per link, and the 10⁻²³ target is a statement about the rarity of pockets in the medium, which weak gauge noise satisfies and order-one roughness does not.**

**References:** Kaplan, PLB 288, 342 (1992); Shamir, Nucl. Phys. B406, 90 (1993); Neuberger, PLB 417, 141 (1998); Golterman & Shamir, PRD 68, 074501 (2003) (from memory); E71, E290, E291.

**Files:** [`r297_domain_wall_on_a_rough_medium.py`](r297_domain_wall_on_a_rough_medium.py) (about 50 s, dense eigenproblems up to 1150×1150), results [r297](results/r297_domain_wall_on_a_rough_medium.txt), figure ![E292](figures/r297_domain_wall_on_a_rough_medium_overview.png)
