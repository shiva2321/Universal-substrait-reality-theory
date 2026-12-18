---
name: Version B dark energy after E250-E255
description: Verdict on B's Lambda dynamics (7 variants, ZAS, Shivam's ideas); read before touching B's dark energy
---
- 2026-12-14 thread "Build a dark-energy model for version B". Entries research/E250-E255, scripts r255-r262 + lam_bench.py, late_data.py (shared engine), results/*.txt, scoreboard figure r262. THEORY_CURRENT.md updated (sec 0 B bullet and tests, scorecard rows, sec 7/8/9, entry list, change log). Big caches (r255 alpha npz 11 MB, r258 73 MB) stayed in the container only; rerun scripts to rebuild.
- Size (E255 wording; CORRECTED by E300-E306, see size-of-dark-energy-e300.md): past light cone = 1.7e243 Planck 4-volumes, 1/sqrt(V) = 2.4e-122 vs observed Lambda 2.8e-122 used a Lambda=0 history; real history 6.4e242, 3.95e-122 vs 2.85e-122, Lambda*sqrt(V)=0.72. It is age^2 and the coincidence problem, not a precision success. Time dependence fails.
- [proved] scale-free no-go (E252): Lambda from V alone has a fixed share per era, Omega = 2.725 alpha (radiation), 1.812 alpha (matter), ratio 0.66; N=S/sqrt(V) is an exact OU process in ln V (rate 1/2); steady Lambda needs a drift (mean).
- Real limits (typed from papers): BBN N_eff 2.99+-0.17 -> |H/Hstd-1|<0.025; Planck 2015 early DE <0.0087/0.0036; z<50 <2%; Das 2307.13743; DESI DR2 BAO Table IV (13 numbers) + Pantheon+ (diag errors); best flat LCDM chi2 711.2 (Om 0.307); best CPL gains only 8.4.
- E250 simple model: early cost 1e-4..1e-2 (E182's 1e-33 was too strict); joint <= 2.5e-10 (alpha 0.18, lenient 30% rule); late data kill it (median dchi2 800-1000; none of 6e7 within 9).
- E251 ZAS Model 2: best joint 1.8e-8 (alpha_t 0.4, mu 3), ~7e-8 with data test; quiet-at-every-step 3e-15.
- E253 variants: Das notch no help (BBN binds); noise off early (matter, collapsed, a^2, step z=330/32) pass early 0.04-0.9 and lenient rule up to 1.2e-4 but 0 of 3e7 each within dchi2<4 (best 5.9); only constant Lambda0 + noise passes, noise alpha <~0.01 (r261).
- E254 Shivam's ideas: positive Lambda=alpha/sqrt(V): Omega 0.97 at BBN when 0.685 today (40-270x too big); |S| rectified: none of 8e6 pass early windows (worse than signed, averages cannot cancel); constant matter creation: dchi2 +75 vs LCDM, rate is an input, creation ~H is exactly LCDM; w=-1 automatic in B (Lorentz invariance), size not fixed; A has no reason for w=-1.
- Net (E255): B's Lambda is an input as in A; dark energy no longer separates A from B; B not ruled out, not preferred. Fair framing: vs flat-prior LCDM ln K -14..-21; vs natural-prior LCDM (1e-123) B wins, but that belongs to the size statement shared by const+noise.
- Not done: other closures (Ahmed-Sorkin), steps at z=3000/9, notch dz 200, links-based noise, full Pantheon+ covariance, CMB itself instead of background.
- Env: pip numpy scipy numba matplotlib; r255 ~2 h, r257/r260 ~25 min each on 4 shared cores. r257 pilot bug (stage2 needs the mask column) was fixed; early-free variants carry a 10-30% start-up loss artefact.
