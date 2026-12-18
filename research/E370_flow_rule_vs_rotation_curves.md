# E370: Does the medium's flow rule explain galaxy rotation curves? (r375)

*Date: 2026-12-15. Lead #4 of E354. Numbering block E370-E379 / r375-r384.*
*Files: [script](r375_flow_rule_rotation_curves.py), [results](results/r375_results.txt), [figure](figures/r375_rotation_curves.png).*
*Data: SPARC (Lelli+2016), 175 galaxies, taken from two public GitHub mirrors that are byte-identical. The official site is blocked here. Cuts as McGaugh+2016: quality<3, inclination>=30, point error<10%: 147 galaxies, 2696 points (paper: 153 / 2693).*

## In plain words

**The flow rule alone fails, as expected. It needs extra pull that grows as the visible pull gets weaker.** The extra pull follows the acceleration, not the radius. No allowed ingredient of the medium makes it. A single new number, a0 about 1.1e-10 m/s^2, does fit, and it happens to sit near c*H0/2pi, but the medium does not derive it.

## What "flow rule alone" means

Firm result (E150, E54): gravity = exact GR in medium words. In the weak, slow limit that is Newton from the visible matter. GR corrections are (v/c)^2 <= 1.6e-6 in these galaxies, so they cannot give a factor 2-10.

## Results (all from the script)

**1. Newton from visible matter (disk 0.5, bulge 0.7, gas as measured).**
- Median observed/visible acceleration = 2.7 overall; 1.4 at g_bar>1e-10, 2.0, 3.1, 4.7 and **7.8** at g_bar<3e-12 (m/s^2).
- Letting each galaxy choose its own disk mass-to-light up to 3 (physical range 0.2-0.8), no halo: median chi2/N = 17; only **16 of 153** galaxies fit (chi2/N<2); median best Y = 1.85 and 83% need Y>0.8. So even the generous version fails.

**2. The radial acceleration relation is real and tight.** One-parameter fit (McGaugh form): **a0 = 1.06e-10 m/s^2** (galaxy bootstrap 0.91-1.32e-10; systematics add about 20%), scatter 0.133 dex; error bars alone give about 0.04 dex.

**3. Formulas with no fitted number.** With a0 typed in from a cosmic formula, nothing tuned to SPARC:

| formula | mean offset | scatter |
|---|---|---|
| Newton (flow rule alone) | +0.43 dex | 0.281 |
| a0 = cH0/2pi, H0 = 67.4 | +0.018 | 0.133 |
| a0 = cH0/2pi, H0 = 73.0 | +0.006 | 0.133 |
| Verlinde-like g_b + sqrt(cH0 g_b/6), H0 = 67.4 | -0.061 | 0.135 |
| Verlinde-like, H0 = 73.0 | -0.072 | 0.134 |
| fitted a0 (1 free number) | +0.015 | 0.133 |

So the cH0 coincidence is real at the 6-10% level (fit / (cH0/2pi) = 0.94-1.02). The Verlinde-like line is only my simple local form of his deep-regime result, not his full extended-mass calculation.

**4. Look-elsewhere check.** The data want a0/(cH0) = 0.155 with a 20% systematic. Of 108 simple coefficients of the form 1/n, 1/(2n) times pi^-1, 1, pi (n up to 12), 12 land inside 20%, including 1/2pi and 1/6. So the match is **not a precision test of any one formula**: about 13% of simple coefficients would do as well. It is a pointer to "a0 is tied to the cosmos", not to a particular coefficient.

**5. Radius or acceleration? (split-half, held-out galaxies.)** Remove the best function of radius alone: scatter stays 0.274 dex (from 0.281). Remove the best function of g_bar alone: 0.142 dex. **The missing pull is set by the visible acceleration, not by how far out you are.**

**6. Does the cosmic Lambda itself push?** Acceleration c^2*Lambda*r/3 at 10-100 kpc is 1e-15 to 1e-14 m/s^2, 1e-5 to 1e-4 of a0. No.

## DF2 and the Bullet Cluster

- **NGC1052-DF2** (the "no dark matter" galaxy, stars about 2e8 Msun, half-light radius 2.9 kpc): Newton from stars alone gives sigma = **6.1 km/s** (script). Observed values in the literature depend on the globular-cluster sample: 14.3 rms with all clusters, <10.5 at 90% (Famaey+2018, read in this thread); lower values (about 8) are from my memory of van Dokkum 2018/Danieli 2019 and not re-checked. MOND isolated gives about 20 (script reproduces 19.9), with the external field of the host 13.4 +4.8/-3.7 (Famaey+2018). So DF2 is *consistent with the flow rule alone* and with MOND plus external field; it does not separate them. It does show that a rule that gives every galaxy the same extra pull (isolated MOND) is in trouble, since galaxies behave differently, and the same SPARC dwarf type gets 2.1x Newton at its edge.
- **Bullet Cluster:** from the literature (Clowe+2006, recalled, not recomputed): the lensing mass peaks sit on the galaxies, offset from the X-ray gas that holds most of the visible mass, at about 8 sigma. A flow rule that sources gravity from visible matter alone puts the pull on the gas. **The flow rule alone fails this**; so does any extra pull that follows visible-matter acceleration unless the extra thing is a separate collisionless component or a field that does not follow gas.

## Verdict

1. Flow rule alone: **ruled out as the whole story** on spirals (factor 2-8, 16/153 fits), and on clusters (literature).
2. Flow rule alone is **fine** for DF2.
3. The extra pull is a **function of acceleration**, scale a0 = 1.06e-10 (+-20%) = (0.94-1.02) cH0/2pi.
4. No free number was tuned to rescue the theory; the only fitted number (a0) is the one the data demand, and it is reported as such.

See E371 for which medium extensions could supply it.
