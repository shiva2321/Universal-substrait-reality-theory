# E246 — A line made only of waves does not stay a line (r251)

*Date: 2026-12-14. Thread "Test strings as waves in the medium". Standalone entry.*
*Files: [`r251_wave_line_versus_defect_line.py`](r251_wave_line_versus_defect_line.py), [`results/r251_wave_line_versus_defect_line.txt`](results/r251_wave_line_versus_defect_line.txt), [`figures/r251_wave_line_versus_defect_line_overview.png`](figures/r251_wave_line_versus_defect_line_overview.png)*

## Question

Shivam's words are "the strings are just a type of waves". Taken literally: a line that is nothing but a wave pattern (no twist built into the medium). Can such a line exist and keep its shape, the way a vortex tube does?

## Prior art

Snake instability of dark solitons: Kuznetsov & Turitsyn (1988), Mamaev, Saffman & Zozulya (1996), Anderson et al., PRL 86, 2926 (2001; solitons decaying into vortices). A vortex is topologically protected (phase winding); a dark-soliton stripe is not.

## What I computed

Medium: 2D Gross–Pitaevskii (healing length 1, sound speed 1). Wave line: the stripe ψ = tanh(x). Defect line (for comparison): the vortex of E242.

**A. Exact linear theory (BdG) of the stripe (computed).** Unstable for every transverse bend with q below about 1.0 (per healing length). Fastest growth 0.2616 at q = 0.70 (e-fold time 3.8); growth 0.0255 at q = 0.05; no bend is too gentle to grow.

**B. Nonlinear run (computed).** 160 × 80 grid, dx = 0.4, dt = 0.02, a bend of amplitude 0.03. Measured growth rate against exact: n = 1: 0.1072 vs 0.1057 (1.014), n = 2: 0.1956 vs 0.1937 (1.010), n = 3: 0.2505 vs 0.2509 (0.999), n = 4: 0.2508 vs 0.2532 (0.991). Fit window 0.04 to 0.3 in bend amplitude, before saturation.

**C. Noisy stripe, long run (computed).** Noise 1e-3 on the field. A vortex counter that skips the π-jump ambiguity at the stripe was checked on a known pair (counts (1,1)) and on a bare stripe (counts (0,0)). The fraction of the line's length that still carries a density node falls from 1.00 (t ≤ 20) to 0.76 (t = 30) and to about 0.1 from t = 40 on. Vortices and antivortices (2 to 5 of each at a time) appear as the line breaks up; the stripe does not come back.

## Plain words

A string made only of waves falls apart: it bends, thins and breaks into twist-defects (vortices) within about 30 to 40 time units here (7 to 10 e-folds, from noise of 1e-3), at the rate the linear theory gives. A twist-defect (vortex) survives. So the stable "string" in a medium has to be a defect with a winding built in, and the "waves" are the wiggles on it (E241), not the string itself.

Status: **computed, rates agree with exact linear theory to 1 %.** Established physics in 2D. A 3D version is known to give vortex rings and lines (not run here).

## References

Kuznetsov & Turitsyn, Sov. Phys. JETP 67, 1583 (1988); Mamaev, Saffman, Zozulya, PRL 76, 2262 (1996); Anderson et al., PRL 86, 2926 (2001). E242.
