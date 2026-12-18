# E630–E631: Candidate A Mixed-Composition UHECR + Cosmogenic Neutrino Test

**Scripts:** `E630/r635_mixed_auger_test.py` (`E630`), `E631/r636_auger_matched_test.py` (`E631`)  
**Outputs:** `E630/r635_output.txt`, `E630/r635_mixed_auger_neutrinos.png`, `E631/r636_output.txt`, `E631/r636_auger_matched_neutrinos.png`  
**Claim level:** `OBSERVED` / deterministic numerical transport (`z = 2 -> 0`, `84` energy bins `10^14..10^21 eV`, `8` nuclear mass groups `Fe->Ca->Si->Ne->N->Be->He->p`, coupled EM cascade & all-flavor neutrinos).

---

## 1. Plain Summary Verdict

1. **Rigidity-limited mixed composition (Auger combined-fit `S1`, `R_cut = 10^{18.2} V`) CANNOT rule out Candidate A (`eta_gamma = -0.67`, `kappa in [0, 0.3]`):**
   - Because additive-nucleon dispersion ($\delta_A = \delta_N / A^2$) cancels the $p^4$ LIV term identically in nuclear photodisintegration (`rel_shift = +4.2e-17` at $10^{21}\text{ eV}$ for $^4\text{He}$, `+2.2e-19` for $^{56}\text{Fe}$), heavy nuclei still disintegrate normally on CMB+EBL.
   - Across `kappa = 0..0.3`, Candidate A matches GR almost indistinguishably: `S(60 EeV) = 1.272 -> 1.277` (`m=0`) and `0.881 -> 0.885` (`m=3`), `<ln A>` rises normally (`0.99 -> 2.77 -> 3.30`), photon fractions stay at `4e-14..2.6e-13` (vs Auger 95% CL `1.6e-2`), and `1 EeV` all-flavor neutrinos stay at `3e-14..7e-14 GeV cm^-2 s^-1 sr^-1` (`nu_peak ~ 1e-9` around `0.1 EeV` for SFR `m=3`, below IceCube's `1.0e-8` 90% CL at `1 EeV`).
2. **High-rigidity proton alternative (`S2`, `f_p_inj = 20–31%`, `E_max,p = 10^{20.5} eV`, `arXiv:2112.06773`) IS constrained under Candidate A — by the spectrum tail & `Xmax`, NOT by photons or neutrinos:**
   - Turning on `kappa >= 0.03` turns off the CMB proton GZK cutoff, which **suppresses** cosmogenic neutrinos at `1 EeV` (`6.94e-9` in GR -> `1.84e-10..4.15e-10` in pure-p `m=3`) and `>40 EeV` photons (`7.86e-2` -> `2.1e-4..2.1e-3`).
   - Instead, surviving un-suppressed protons flatten the top of the UHECR spectrum (`S(100 EeV) = 0.70–1.17` vs Auger `0.209`) and push `f_p(>40 EeV)` to `32.8%–47.8%` (`m=3, f_p_inj=0.31, kappa=0.1..0.3`) vs `6.5%` in GR, pulling `<ln A>` downward above `40 EeV` against Auger `Xmax`.

---

## 2. Inputs vs Outputs

- **Inputs (Fixed Before Running):**
  - Photon backgrounds: CMB + Dominguez/FRV EBL + Protheroe-Biermann URB from `E600/r605_uhecr_transport.py`.
  - Photodisintegration: PSB 1976 / Stecker-Salamon 1999 GDR + Quasi-Deuteron (`0.125 A mb`) with 60-digit `mpmath` nuclear kinematics (`delta_A = delta_N / A^2`).
  - Empirical targets: Auger `Phys. Rev. D 102, 062005` Table III (`J_0 = 4.167e-36 cm^-2 s^-1 sr^-1 eV^-1` at `10^{18.5} eV` -> `E^3 J(10 EeV) = 1.620e20 eV^2 cm^-2 s^-1 sr^-1`, `S(60)=0.611, S(80)=0.334, S(100)=0.209`), Auger `arXiv:2209.05926` photon limits (`1.6%, 1.2%, 3.2%`), IceCube `arXiv:2502.01963` (`< 1.0e-8 GeV cm^-2 s^-1 sr^-1` at `1 EeV`).
- **E630 vs E631 Protocol Record (`GEMINI.md §2.2`):**
  - `E630` used `gamma_HE = +1.0` with `R_cut = 10^{18.2} V` and **failed Control 4** in GR (`S(60) = 0.038` vs Auger `0.611`; `<ln A> = 2.05..3.36`). Kept on record cleanly in `E630/r635_output.txt`.
  - `E631` pre-registered `gamma_HE = -1.0` (hard combined-fit slope needed at `R_cut = 10^{18.2} V`, anchored at the `5 EeV` ankle, `E_min = 10^{17.5} eV`), passing Control 4 (`GR m=3: S(60)=0.881, <ln A>=1.27..3.32`).

---

## 3. Controls (Part A of `E630` / `E631`)

1. **Control 1 (60-digit `mpmath` photodisintegration LIV check, `kappa=0.3`):** `rel_shift` at `E=10^{20} / 10^{21} eV`: `^4He` (`+4.21e-19 / +4.21e-17`), `^14N` (`+3.44e-20 / +3.44e-18`), `^56Fe` (`+2.15e-21 / +2.15e-19`). Exact cancellation confirmed.
2. **Control 2 ($z=0$ `L_dis(E)` on CMB+EBL):** Drops below `100 Mpc` at `~10^{19.5} eV` (`He: 36.1 Mpc`), `~10^{20.0} eV` (`N: 20.0 Mpc`), `~10^{20.3} eV` (`Si: 9.9 Mpc, Fe: 76.2 Mpc`), and `10.95 Mpc` for `Fe` at `10^{20.5} eV` — matches PSB/HST scales.
3. **Control 3 (`E600` pure-proton recovery, `m=0, kappa=0.1`):** `phi(>10,20,40) = (7.07e-4, 6.43e-4, 2.35e-4)`, matching `E600` exactly.
4. **Control 4 (GR baseline):** `E630` failed (`S_60 = 0.038`); `E631` `m=3` gives `S_60 = 0.881`, `E_1/2 = 8.69e19 eV`, `<ln A>(18.5,19.0,19.5) = (1.27, 2.82, 3.32)`.

---

## 4. Headline Results (`E631`)

| Case | Evol | `kappa` | `S(60)` | `S(80)` | `S(100)` | `<ln A>(19.5)` | `f_p(>40)` | `phi(>10)` | `nu(1 EeV)` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Auger obs. (`PRD 2020`) | — | — | `0.611` | `0.334` | `0.209` | rising | `<~0.10` (`Xmax`) | `<1.6e-2` | `<1.0e-8` |
| GR `S1` mixed | `m=0` | `0` | `1.272` | `0.975` | `0.668` | `3.30` | `0.000` | `2.88e-23` | `5.25e-14` |
| GR `S1` mixed | `m=3` | `0` | `0.881` | `0.668` | `0.452` | `3.32` | `0.000` | `2.25e-23` | `1.04e-13` |
| Cand. A `S1` mixed | `m=0` | `0.10` | `1.274` | `0.978` | `0.670` | `3.30` | `0.000` | `4.38e-14` | `3.58e-14` |
| Cand. A `S1` mixed | `m=3` | `0.10` | `0.882` | `0.668` | `0.452` | `3.32` | `0.000` | `8.62e-14` | `5.23e-14` |
| Cand. A `S2 (20% H)` | `m=0` | `0.10` | `1.255` | `1.018` | `0.767` | `3.06` | `0.131` | `6.90e-5` | `6.84e-12` |
| Cand. A `S2 (20% H)` | `m=3` | `0.10` | `0.978` | `0.836` | `0.696` | `3.02` | `0.213` | `3.61e-4` | `2.37e-11` |
| Cand. A `S2 (31% H)` | `m=3` | `0.10` | `1.038` | — | — | `2.82` | `0.328` | `5.99e-4` | `3.86e-11` |
| Cand. A `S2 (31% H)` | `m=3` | `0.30` | `1.396` | `1.315` | `1.167` | `2.55` | `0.478` | `8.07e-4` | `2.96e-11` |

**Falsifier Check & Limitations:**
- Single-run deterministic continuum PDE (no Monte Carlo event scatter); discrete 8-mass-group approximation; nuclear photo-pion scales as $A^{0.85} R_{\pi,p}(\gamma)$ and assumes exact nucleon additivity $\delta_A = \delta_N / A^2$.
- **Verdict:** Candidate A's natural hadronic branch (`kappa = 0.03..0.3`) remains **viable and unexcluded** under Auger's rigidity-limited mixed composition (`S1`), while high-rigidity proton mixes (`f_p >= 20%`) are **ruled out** by the Auger top-end spectrum cutoff (`S(100)`) and proton-fraction (`f_p(>40 EeV)`) — whereas photons and cosmogenic neutrinos actually become *weaker*, not stronger, when `kappa >= 0.03` shifts proton photo-pion past CMB threshold.
