# E631 Pre-Registration — Candidate A vs Auger-Matched GR Mixed Baseline

**Experiment ID:** `E631` (`r636_auger_matched_test.py`)  
**Supersedes:** `E630` (`r635_mixed_auger_test.py`, where `gamma_HE = +1.0` with `R_cut = 10^{18.2} V` failed Control 4 in GR: `S_60 = 0.038` vs Auger `0.611`). Per `GEMINI.md §2.2`, `E630` stays on record and `E631` fixes the sign of `gamma_HE` to `-1.0` (`Q_A ~ E^{+1.0} exp(-E/(Z R_cut))`) matching Auger combined-fit behavior (`13 EeV` instep from `He`, `46 EeV` cutoff from `N/Si`), plus setting `E_min = 10^{17.5} eV` on the extragalactic LE component anchored to the `5 EeV` ankle.  
**Date:** 2026-12-18

---

## 1. Frozen Protocol Changes Relative to E630 (Everything Else Identical)

1. **HE Mixed Core (`arXiv:2211.02857` hard-index regime):**
   - $\gamma_{\text{HE}} = -1.0$ (i.e. $E^{-\gamma_{\text{HE}}} = E^{+1.0}$ below rigidity cutoff), $\log_{10}(R_{\text{cut,HE}}/\text{V}) = 18.2$, injected at fixed rigidity on `{H, He, N, Si, Fe}` with relative prefactors at $10^{18}\text{ eV}$: `{1: 0.05, 4: 0.35, 14: 0.45, 28: 0.12, 56: 0.03}` (identical species mix to `E630`), $E_{\min} = 10^{17.5}\text{ eV}$.
2. **LE Sub-Ankle Extragalactic Component:**
   - $\gamma_{\text{LE}} = 3.3$, $\log_{10}(R_{\text{cut,LE}}/\text{V}) = 18.5$, `{1: 0.70, 4: 0.30}`, $E_{\min} = 10^{17.5}\text{ eV}$, normalized so LE and HE match differential flux at $E_{\text{ankle}} = 5.0 \times 10^{18}\text{ eV}$.
3. **S2 High-Rigidity Proton Alternative (`arXiv:2112.06773`):**
   - Same HE + LE core, plus high-rigidity proton component ($\gamma_p = 2.2$, $E_{\max,p} = 10^{20.5}\text{ eV}$) with `f_p_he in {0.05, 0.10, 0.20, 0.31}` relative to HE+LE above `10^{18} eV` (and also tracking `f_p(10 EeV)` and `f_p(>40 EeV)` at Earth `z=0`!).

---

## 2. Success Gate on GR Control 4 Before Evaluating Candidate A

In **GR (`kappa = 0, eta_g = 0, m = 0`)**:
- `S_spec(60 EeV)` within factor `~2` of Auger `0.611` (`0.30 <= S_60 <= 1.00`),
- `E_{1/2}` around `40–70 EeV`,
- `<ln A>` rising from `10^{18.5} eV` to `10^{19.5} eV` without exceeding `Fe` (`<= 4`),
- Photon fractions & IceCube `1 EeV` neutrino flux well below Auger/IceCube limits.

If Control 4 passes, test Candidate A (`kappa in {0, 1e-4, 0.01, 0.03, 0.1, 0.3}`, `m in {0, 3}`) across S1 and S2 against Auger spectrum, `<ln A>`, photon bounds, and IceCube `12.6-yr` limits.
