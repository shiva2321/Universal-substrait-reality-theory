# E391: Superfluid phonon pull against SPARC (numbers)

*Date: 2026-12-15. Script r396, output research/results/r396_results.txt. Data: SPARC rotmod + Table 1 (same cuts as r375: Q<3, inclination 30 deg or more, point error under 10%, Y_disk 0.5, Y_bulge 0.7). 147 galaxies, 2696 points.*

## In plain words
The superfluid pull fits the rotation curves about as well as MOND, because it is MOND in the galaxy regime. Its bare form is slightly worse than the RAR shape, and no form picks out cH0/2pi.

## Results (a0 fitted, one number per model)

| Model | a0 fitted | a0 / (cH0/2pi, H0 67.4) | scatter | scatter at cH0/2pi |
|---|---|---|---|---|
| RAR (McGaugh 2016) | 1.16e-10 | 1.11 | 0.133 dex | 0.134 |
| Superfluid phonon, g_b + sqrt(a0 g_b) | 7.6e-11 | 0.73 | 0.138 dex | 0.145 |
| Simple MOND nu | 1.13e-10 | 1.09 | 0.133 dex | 0.133 |
| Deep-MOND only, sqrt(a0 g_b) | 2.3e-10 | 2.20 | 0.189 dex | 0.256 |

Mean residual (observed minus model, dex) by g_bar bin, weak to strong field: RAR -0.006, -0.013, +0.004, +0.013, +0.004; superfluid sum +0.048, +0.020, +0.008, -0.021, -0.069. The superfluid sum drifts by 0.12 dex across the range, so its a0 depends on which fields you fit. Caveat: Berezhiani-Khoury switch the phonon force off in strong fields; I did not code that, so this is the bare form only.

## Condensate extent check
Using an isothermal halo and n lambda^3 > 2.612: for m = 0.6 to 5 eV, every SPARC point lies inside the condensate (0 percent outside). So SPARC cannot test the condensation edge; clusters and big halos must (E390).

## Status
Computed here. The fit is a descriptive check, not a derivation. Look-elsewhere: four forms tried, all listed. Not tested: external-field effect, high-z RAR.
