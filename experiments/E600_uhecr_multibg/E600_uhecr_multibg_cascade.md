# E600: Multi-Background UHECR + Bethe–Heitler + EM-Cascade Transport with Hadronic LIV (`kappa`)

*Date: 2026-12-18 · Script: `r605_uhecr_transport.py` · Output: `r605_output.txt`, `r605_summary.json` · Figure: `r605_uhecr_transport.png` · Pre-reg: `PREREG.md` · Follows E141, E360, E581.*

## 1. Claim Tested
E581 (`r585`) claimed that if Candidate A's hadrons inherit a natural fraction `kappa in [0.03, 0.3]` of the photon's subluminal dispersion (`eta_gamma = -0.67` at `a = 3.15 l_P`), photo-pion production switches off completely above `~10^19 eV` (`B(10 EeV) ~ 10^-10` to `0`), making Candidate A photon-silent and degenerate with "no UHE protons."

**Plain verdict:** **E581's "zero-photon / complete switch-off (`B ~ 10^-10`)" claim is REFUTED when the Extragalactic Background Light (EBL) is included, but Auger's `1.6%` photon limit still does NOT exclude Candidate A at `kappa = 0.03–0.3` today.**
Once `kappa` shuts off CMB photo-pion (`eps_th ~ 0.08–0.25 eV` at `100 EeV`), protons continue producing pions on the **EBL**, while `>10 EeV` photons stream freely across the Universe (`~4000 Mpc` vs GR's `2.1 Mpc`). This leaves Candidate A **`13–20x` brighter (`74–107x` under `(1+z)^3` SFR evolution)** than GR at `>10 EeV`—never dropping below `B = 1.0`. However, because GR's own pure-proton fraction on standard PB96 URB is `5.8e-5`, Candidate A's pure-proton fraction plateaus at **`0.064%–0.071%` (`m = 0`)** or **`0.29%–0.35%` (`m = 3` SFR)**—still `4.6–25x` below Auger's `1.6%` limit even for 100% protons. Meanwhile, suppressing CMB GZK cooling makes the proton spectrum at `60 EeV` **`3.0–7.4x` brighter** (`S_GZK(60)`), erasing the GZK cutoff for protons.

## 2. Headline Metrics (`[computed]`, 1D coupled cosmological transport `z = 2 -> 0`)
Baseline source: pure protons, `dN/dE ~ E^-2.2 exp(-E / 10^20.5 eV)`, uniform comoving evolution (`m = 0`), Franceschini/Domínguez-scale EBL (`1x`), Protheroe–Biermann-scale URB (`standard`), `r_e = eta_e/eta_gamma = 1.0`, `B_IGMF = 0`.

| `kappa` | `B_cmb_only` (E581-style) | `B_full(>10 EeV)` | `phi_A(>10 EeV)` (100% p) | `phi_A(>20 EeV)` | `phi_A(>40 EeV)` | `S_GZK(60 EeV)` |
|---:|---:|---:|---:|---:|---:|---:|
| `0` | `430.5` | `618.8` | `3.60e-2` (3.6%) | `2.68e-2` | `2.60e-2` | `1.00` |
| `1e-5` | `42.1` | `252.6` | `1.46e-2` (1.5%) | `1.12e-2` | `7.58e-3` | `1.47` |
| `1e-4` | `4.11e-3` | `137.9` | `7.87e-3` (0.79%) | `3.78e-3` | `1.41e-3` | `1.84` |
| `1e-3` | `7.69e-15` | `28.1` | `1.57e-3` (0.16%) | `8.88e-4` | `4.67e-4` | `2.02` |
| `1e-2` | `0.0` | `14.0` | `7.34e-4` (0.073%) | `6.43e-4` | `5.77e-4` | `2.35` |
| **`0.03`** | `0.0` | **`13.0`** | **`6.38e-4` (0.064%)** | `7.39e-4` | `4.84e-4` | **`2.96`** |
| **`0.10`** | `0.0` | **`16.3`** | **`7.07e-4` (0.071%)** | `6.43e-4` | `2.35e-4` | **`4.75`** |
| **`0.30`** | `0.0` | **`20.1`** | **`7.07e-4` (0.071%)** | `3.53e-4` | `6.35e-5` | **`7.36`** |

- **`kappa_crit`:** `B_full(>10 EeV)` **never** crosses `1.0` across `[0, 0.3]`. For Auger `1.6%` (`f_p = 0.31`), `0.31 * phi_A < 1.6%` for all `kappa >= 0` (`phi_A` reaches `1.5%` at `kappa = 1e-5` for `f_p = 1.0`, `3.6%` at `kappa = 0`).

## 3. Null Controls & Baselines (All Run Before Headline)
1. **Control 1 (Zero photon background):** Adiabatic-only transport gives `I_g(>10 EeV) = 0.00e+00` strictly.
2. **Control 2a (GR local attenuation & loss lengths at `z = 0`):**
   - Photon CMB attenuation at `2.2 PeV`: `7.06 kpc` (literature Gould–Schreder ~`8–10 kpc`).
   - Photon CMB+EBL+URB attenuation at `10 / 20 / 50 EeV`: `2.10 / 2.94 / 3.20 Mpc` (PB96 range `~1–10 Mpc`; CMB-only `2.49 / 4.60 / 10.44 Mpc`).
   - Proton Bethe–Heitler `L_BH` at `3 / 10 / 20 / 50 / 100 EeV`: `3096 / 1357 / 1191 / 1254 / 1465 Mpc` (matches Berezinsky ~`1.2 Gpc` minimum near `20 EeV`).
   - Proton photo-pion `L_pi` at `50 / 100 / 200 EeV`: `2048 / 145.7 / 31.0 Mpc`.
3. **Control 2b (GR cosmological pure-proton `phi_1(>10 EeV)`):** `5.82e-5` (baseline), `7.93e-5` (minimal URB), `4.99e-5` (SFR `m=3`), sitting near the lower edge of Gelmini et al. (`arXiv:0706.2181`: `1e-4` to `few e-2`).
4. **Control 3 (CMB-only `kappa` sweep):** Reproduces E581's collapse (`B_cmb` falls from `430.5` at `kappa=0` to `42.1` at `1e-5`, `4.1e-3` at `1e-4`, `7.7e-15` at `1e-3`, and `0` above `1e-2`).

## 4. Channel Isolation & Sensitivity Brackets
- **Why `B_full` stays `13–20`:** Channel ablation at `kappa = 0.03 / 0.10`:
  - `no-EBL (BH + CMB only)`: `B = 1.13e-9` / `5.56e-10` (Bethe–Heitler pairs sit at `~10^15–10^17 eV`, too soft to populate `>10 EeV`).
  - `no-BH (EBL photo-pion only)`: `B = 48.3` / `40.1`!
  - `Full (EBL + BH)`: `B = 13.0` / `16.3` (Bethe–Heitler cools protons above `50 EeV` slowly, reducing the high-energy proton pool available for EBL photo-pion by ~`2.5–3.7x`).
- **Sensitivity brackets at `kappa = 0.03` / `0.10` (`B_full`, `phi_A(>10 EeV)`):**
  - High EBL (`2x`): `B = 25.6 / 32.1`, `phi_A = 1.28e-3 / 1.41e-3`.
  - Minimal URB (`0.1x`): `B = 9.53 / 12.0`, `phi_A = 6.38e-4 / 7.07e-4` (identical `phi_A`, since Candidate A is already transparent; `B` changes only via GR denominator).
  - Electron `r_e = 0` or `2`, and `B_IGMF = 1.0 nG`: unchanged to 3 digits (`>10 EeV` photons stream without pair-producing, and BH pairs are below `10 EeV`).
  - SFR evolution (`m = 3.0`): `B = 73.7 / 107`, **`phi_A = 2.89e-3 / 3.48e-3` (`0.29%–0.35%`)**.
  - Steep `alpha = 2.5, E_max = 1e20 eV`: `B = 24.3 / 31.7`, `phi_A = 2.28e-4 / 2.64e-4`.

## 5. What Failed & Limitations
- **What failed:** E581's conclusion that `B(10 EeV) -> 10^-10` at natural `kappa` failed because EBL photo-pion (`0.08–0.25 eV`) remains open. Also, Candidate A is **still not excluded** by Auger's `1.6%` bound at `kappa >= 0.01` (`0.06–0.35% < 1.6%`).
- **Limitations:** 1D homogeneous source distribution (no local-cluster overdensity or deflections); parametric EBL/URB SEDs rather than full tabulated FRV08/Domínguez grids; continuous Bethe–Heitler approximation without full differential pair-energy spread; protons only (no heavy/intermediate nuclear cascade, though E581 already noted nuclear photodisintegration shifts cancel for additive nucleons).

## 6. Falsifier Status & Next Observable
- **Falsifier verdict:** Under the pre-registered criterion (`B_full(10 EeV) >= 1` vs `<< 1`), **E581's photon-silence claim is refuted** (`B_full = 10–107` across every bracket), **while Auger's current `1.6%` bound remains safe** (`phi_A = 0.02–0.35%`).
- **Sharpest physical discriminant for natural-`kappa` Candidate A:** Instead of a `1.6%` photon excess alone, natural `kappa >= 0.01` **switches off the proton GZK cutoff (`S_GZK(60 EeV) = 3.0–7.4`)** while leaving a **`0.06%–0.35%` (pure-proton) / `~0.02%–0.1%` (30% proton)** `>10 EeV` photon floor. Thus, if `AugerPrime`/`GRAND` establishes a GZK-suppressed proton spectrum at `50–100 EeV`, natural `kappa` is excluded; if protons extend unbroken above `60 EeV`, a `~10x` deeper photon search (`~0.16%`) under SFR evolution could probe `kappa = 0.03–0.3`.
