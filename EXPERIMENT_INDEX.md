# Complete Experiment Index (`E0–E690`)

Every numbered calculation, audit, and simulation across the 2-month investigation lives in the repository with its script and saved output. Blocks `E0–E380` live under `research/`, pre-audit USRT v1 artifacts live in `archive/`, and blocks `E390–E690` are grouped cleanly under [`experiments/`](experiments/README.md).

Verdict tags:
- **`KEPT / EXACT`**: algebra or consistency check that holds without contradiction.
- **`COMPUTED`**: numerical simulation result (note dimensional scope).
- **`REFUTED / KILLED`**: idea ruled out by calculation, internal contradiction, or data.
- **`OPEN`**: partial result or unresolved theoretical input.

---

## Stage 1 — Early USRT v1 & Independent Audit (`E0–E51`)

| Block | Location | Focus | Verdict |
|---|---|---|---|
| Pre-audit v1 drafts | [RESEARCH_PREPRINT_USRT.md](archive/usrt_legacy_docs/RESEARCH_PREPRINT_USRT.md), [UNIFIED_SUBSTRATE_REALITY_THEORY_TREATISE.md](archive/usrt_legacy_docs/UNIFIED_SUBSTRATE_REALITY_THEORY_TREATISE.md), `archive/usrt_legacy/` | Initial USRT ("Planckions", `m_e` fits, superfluid dent) | Audited & corrected in `audit/` |
| `E0` (Oct 2026 Audit) | [audit/USRT_AUDIT_REPORT.md](audit/USRT_AUDIT_REPORT.md) | Independent check of v1 claims (`17–33%` crystal anisotropy, fitted `m_e` 42–5523 sigma) | `REFUTED / KILLED` v1 derivations |
| `E1–E51` (`r01–r56`) | [research/LAB_NOTEBOOK.md](research/LAB_NOTEBOOK.md) | Dent antigravity (`r01`), Levin–Wen (`r02`), fluid-space stages 1–5 (`r33–r55`), `E50` audit, `E51` Koide anomaly check ([`archive/koide_anomaly/`](archive/)) | `E50` separated GR rewrite from new physics |

---

## Stage 2 — Gravity, Horizons, Matter, Cosmology & Audits (`E52–E380`)

All files in [`research/`](research/) unless noted; consolidated narrative in [`research/THEORY_CURRENT.md`](research/THEORY_CURRENT.md).

| Block | Key Files (`research/`) | Topic | Verdict |
|---|---|---|---|
| `E52–E60` | `E52`–`E60` (fluid/texture) | Jacobson horizon isotropy (`E52, E57, E59`), why conserved fluids fail (`E55, E56`), ADM constraint split (`E60`), Poisson cell-geometry fix (`E59`) | `KEPT / EXACT` (ADM = GR; `c_flow < 1e-7`); `REFUTED` pure fluid gravity |
| `E61–E68` | `E61, E62, E64–E68` | Soliton mass `E=mc^2` (`E61`), black-hole whirlpools & inner-horizon bounce instability (`E62–E68`, [`BLACK_HOLES_IN_THE_MEDIUM.md`](research/BLACK_HOLES_IN_THE_MEDIUM.md)) | `REFUTED` fast white-hole bounce |
| `E70–E71` | `E70, E71` | Mass gap & folds/winding labels | Folded into `E172–E223` |
| `E80–E82` | `E80, E81, E82` | One light cone (`10^-23` rest-frame cost, A vs B split), naive swerve (`10^118`), smeared-operator wave heating (`E82`) | `OPEN` (created A vs B split) |
| `E90` | `E90_horizon_temperature_random_substrate.md` | Unruh temperature on crystal vs random substrate | `KEPT` (Verlinde = Jacobson slope) |
| `E110–E120` | `E110, E120` | Classical local fluid for quantum (`E110`), disturbance memory (`E120`) | `REFUTED` (`E110`); superseded (`E204`) |
| `E140–E141, E360` | `E140, E141, E360` | Candidate A UHE photon test (`eta_gamma = -0.67` at `3.15 l_P`), Auger proton-fraction gate (`E360`) | Conditional (`E581, E600, E630` updated) |
| `E150–E160` | `E150, E151, E160` | Flow rule (`lambda = 1`, no elastic space), one-loop speed leak in A (`E160`) | `KEPT` (`E150`); heavy cost on A (`E160`) |
| `E170–E175` | `E170–E175` | Qubit medium, even fold rings (`E173` killed for `e, mu, tau`), lepton chance odds (`E175`) | `REFUTED` even rings for charged leptons |
| `E180–E184` | `E180–E184` | Retarded propagators on causal sets (1+1D massive, 3+1D sourced scalar, early-universe Lambda, soliton check) | `COMPUTED` (window `1e-28..2e-19 m` replaces `E82` tuning) |
| `E190–E193` | `E190–E193` | Trapped energy under vacuum pressure (`M = 4BV`) | `KEPT` for hadrons (MIT bag); `REFUTED` for leptons/fluid `P` |
| `E200–E204` | `E200–E204` | Self-tuning `P=0` dust (`E200`), `Z3` quark thirds (`E201`), EM flux channel (`E202`), Bohmian Born rule (`E203`), GW memory (`E204`) | `REFUTED` (`E200` as DE); `OPEN` (`E201–E204`) |
| `E210–E211` | `E210, E211` | Cosmic events stirring CMB (`12%` only, tired light killed), resonance gravity (`15 yr` energy loss fail), medium viscosity | `REFUTED` tired light & resonance gravity |
| `E220–E223` | `E220–E223` | Lepton knots & Hopfion energy vs action (`10^-6 hbar` wall) | `REFUTED` knots as lepton mass source |
| `E230–E235` | `E230–E235` | Relational time (`ephemeris 2e-9`, WdW, Tolman, counted ticks) | `KEPT / EXACT` (reproduces GR time; favors B story) |
| `E240–E248` | `E240–E248` | Strings as vortex/flux tubes (`0.184 GeV^2` meson Regge slope yes; wave-line instability `0.26`, no graviton, leptons `10^3–10^7x` too big) | `KEPT` for QCD mesons; `REFUTED` for electrons/gravity |
| `E250–E255` | `E250–E255` | Everpresent Lambda & ZAS Model 2 vs SN + DESI DR2 (`Delta chi^2 ~ 800–1000`, `0` of `6e7` histories within `9`) | `REFUTED` dynamical everpresent Lambda |
| `E260–E269` | `E260–E269` | Lepton mass route search & round 2 (point defects `10^-46` stiffness, Lode strain angle `5e-6`, QED pole shift `226 sigma`) | `OPEN` (target narrowed to `u^2 = 2`) |
| `E270–E275` | `E270–E275` | Re-audit of 38 kills (0 reversed), Compton wall (`E271`), neutrino even ring (`>=0.077 eV`), Sumino scale, retarded vs delayed pull | Confirmed; `E272` neutrino ring open |
| `E280–E288` | `E280–E288` | Search for principle behind Koide `u^2=2` (`10` faces, springs, 3-ring `V=-t`, Sumino `alpha_F=4 alpha` fix, Koide potential loop leak) | `REFUTED / OPEN` (~16.5-bit tuning stays) |
| `E290–E295` | `E290–E295` | Chiral zero modes on layered domain walls (`M0 e^{-M0 d}`, beats `E271` wall, `beta < 3e-11`) | `COMPUTED` (viable mechanism; `M0 d` input) |
| `E300–E306` | `E300–E306` | Why `1/sqrt(V) = 3.95e-122` hits `Lambda` (`Lambda sqrt(V) = 0.72` = cosmic age squared; foliar/tracker fits to SN+DESI+Planck) | Re-calibrated (`0–4.4` bits, not a dynamics win) |
| `E310–E319` | `E310–E319` | Chemistry & atomic precision tests (`|1+w| < 1e-6`, spin-frame `< 2.4e-25`, electron = 2 exact states, `x44` mass window, Cs-Rb `alpha`) | Consistency bounds; 3rd price for A |
| `E320–E326` | `E320–E326` | Six anomalies (`r_p`, `muon g-2`, `H0`, `Li`, `S8`, `tau_n`; A flow bound `c2 <~ 0.004`) | Silent on all six; bounds A |
| `E330–E337` | `E330–E337` | Force strengths (`1/alpha_MPl = 33, 49, 53`), Sakharov induced couplings killed (`E332`), flux channel Coulomb repulsion (`E333`), `U(n_c)` states (`E334`), numerology guard (`E336`) | `REFUTED` Sakharov; `3` & couplings stay inputs |
| `E340–E341` | `E340, E341` | Independent referee audit (A/B split by sector, typed inputs, 80-script re-run) | Corrected framing & scope |
| `E350–E354` | `E350–E354`, [`Video_transcripts/`](Video_transcripts/) | Analysis of ~630 YouTube physics transcripts for leads | 12 leads extracted (launched `E360–E380`) |
| `E370–E380` | `E370, E371, E380` | Galaxy rotation curves vs flow rule (`E370` vs SPARC/RAR/DF2/Bullet), lab superradiance (`E380`) | `REFUTED` simple flow-rule rotation curves |

---

## Stage 3 — Targeted Follow-Ups & Exploration Threads (`E390–E590`)

| Block | Folder | Topic | Verdict |
|---|---|---|---|
| `E390–E392` | [`experiments/E390_dark_matter/`](experiments/E390_dark_matter/) | Superfluid dark matter & SPARC phonons | Alive only as hidden sector (`4–5` inputs); clusters short |
| `E400` | [`experiments/E400_a0_horizon/`](experiments/E400_a0_horizon/) | Cosmic horizon `a0 ~ c H0 / 2 pi` | Fails `1/(2 pi)` derivation |
| `E410–E412` | [`experiments/E410_fluid_gravity_horizons/`](experiments/E410_fluid_gravity_horizons/) | Fluid-gravity duality at horizons (`eta/s`) | Exact duality in wave sector, not fluid identity |
| `E420–E422` | [`experiments/E420_spin_half_defects/`](experiments/E420_spin_half_defects/) | Spin-1/2 from defects (`4 pi` holonomy, hedgehog, random graph fermion) | Works cleanly; no light electron mass |
| `E430–E438` | [`research/`](research/) (`E430–E438`) | Electron as hole/filled-sea/Arnold-tongue/Kitaev/Mathieu/cubic sound | Classical hole fails wall; sea gap needs exact sublattice symmetry |
| `E450–E453` | [`memory/newton-g-e450.md`](memory/newton-g-e450.md) | Newton's `G` from grain counting (`a = 0.6–6 l_P`) | `G` remains an input |
| `E460–E462` | [`experiments/E460_timescape_constants/`](experiments/E460_timescape_constants/) | Void-wall timescape clocks & drifting constants | `REFUTED` / reduces to constant |
| `E470–E476` | [`research/`](research/) (`E470–E476`) | 4D growth/BD parallel tempering to `N=256`, arrow of time, BH area law, neutrino ring vs 2026 data | `4D` stays unselected (two-layer preference); `Sum m_nu >= 0.077 eV` |
| `E480–E530` | [`experiments/E480_constants_fingerprints/`](experiments/E480_constants_fingerprints/), [`E490`](experiments/E490_electron_4D/), [`E500`](experiments/E500_vacuum_eos/), [`E510`](experiments/E510_lepton_edge_families/), [`E520`](experiments/E520_left_handed_weak/), [`E530`](experiments/E530_a0_medium_rules/) | Constants, 3D mesh fermion speed (`0.983`), `rho+P=0`, 3 edge families, chiral wall leak (`tau`), `a0` rules | `E520` causal set mirror-blind without orientation |
| `E540–E570` | [`experiments/E540_vedic_texts/`](experiments/E540_vedic_texts/), [`experiments/E570_vedic_round4/`](experiments/E570_vedic_round4/) | Audit of Hindu philosophical texts as structural analogies (*rupak*) | Poetic/conceptual parallels only; numerical matches fail |
| `E550–E560` | [`experiments/E550_synthesis_board/`](experiments/E550_synthesis_board/), [`experiments/E560_hidden_wall/`](experiments/E560_hidden_wall/) | Four-problem summary board; hidden wall on random `3D x 26` layers (`jitter^2` leak, `c_f/c_s = 0.33–0.69`, `K` non-universal) | Killed `51.5 vs 53.0` match; `M > 30 GeV–3 TeV` wall toy |
| `E580–E581` | [`experiments/E580_prediction_search/`](experiments/E580_prediction_search/) | Search for one forced testable prediction; CMB-only hadronic LIV photo-pion (`B ~ 1e-10`) | Superceded by `E600` (`B ~ 1e-10` refuted!) |
| `E590` | [`experiments/E590_puzzle_brainstorm/`](experiments/E590_puzzle_brainstorm/) | Grow-then-relax rules, Maxwell `z=6`, `a0(z)` vs high-z BTFR, `85 um` Eot-Wash | All 4 negative (`H(z)` `a0` disfavored, `85 um` excluded) |

---

## Stage 4 — Definitive GPU, Astrophysical & Algebraic Stress Tests (`E600–E690`)

Every folder below contains a pre-registered `PREREG.md`, standalone Python/PyTorch script, full saved output `.txt`, chart `.png`, and verdict report `.md`.

| Block | Folder | Experiment | Main Verdict |
|---|---|---|---|
| `E600` | [`experiments/E600_uhecr_multibg/`](experiments/E600_uhecr_multibg/) | Full `CMB+EBL+URB` + Bethe–Heitler + EM-cascade UHECR transport (`z=2->0`) | **Refutes `E581`'s `1e-10` photon silence:** EBL keeps `B = 13–107`; proton `phi(>10)=0.06–0.35%` stays below Auger `1.6%`; erases GZK cutoff |
| `E610` | [`experiments/E610_causal_set_3plus1d/`](experiments/E610_causal_set_3plus1d/) | Candidate B 3+1D massive scalar + `lambda phi^3` + swerve on RTX 3060 GPU | **`m^4` scaling holds (`4.02`)**, ruling out `E340`'s `m^2` blow-up fear; `lambda phi^3` grows smoothly (`t^1.0..1.75`); no positive swerve |
| `E620` | [`experiments/E620_spin1_spin_half/`](experiments/E620_spin1_spin_half/) | Candidate B 3+1D Spin-1 EM & Spin-1/2 Dirac on GPU (`20 seeds`) | **2nd-order Dirac `K_N` passes** (`<=1.4e-3` spin drift, `v=c`, `m^4.02`); 1st-order `delta'(s^2)` fails (`s^2=1.26`); `A^mu` works (`0.973c`) |
| `E630–E631` | [`experiments/E630_mixed_auger/`](experiments/E630_mixed_auger/), [`experiments/E631_auger_matched_neutrinos/`](experiments/E631_auger_matched_neutrinos/) | Candidate A mixed-composition UHECR (`Fe->p`) + IceCube 12.6-yr neutrinos | Photodisintegration has zero LIV shift (`<=4.2e-17`); **Candidate A survives Auger mixed `S1`** (`phi~1e-13, nu~5e-14`), while `>=20% H` fails `60–100 EeV` cutoff |
| `E640` | [`experiments/E640_sj_quantum_mechanics/`](experiments/E640_sj_quantum_mechanics/) | Covariant Sorkin–Johnston multi-particle QM in 1+1D & 3+1D causal sets (`20 seeds`) | **Overturns `E203` for covariant QFT:** exact `0.00e+00` spacelike microcausality, `[qA,qB]=0`, Bell `2.828` with **no preferred frame** |
| `E650` | [`experiments/E650_weyl_and_octonions/`](experiments/E650_weyl_and_octonions/) | Intrinsic 3+1D Weyl chirality on GPU (`N=4096`) + $\mathbb{C}\otimes\mathbb{O}$ `Cl(6)` verification | Smoothed Weyl hits `<sigma_z>=-0.953` without 5th dim (bare link fails); `Cl(6)` derives 1-gen `SU(3)` & exact `Q=[0, 1/3 x 3, 2/3 x 3, 1]` |
| `E660` | [`experiments/E660_koide_rg_casimir_wall/`](experiments/E660_koide_rg_casimir_wall/) | Koide RG attractor test (`400 starts`) + Casimir / Goldberger–Wise wall hierarchy | **Refutes Koide RG attractor**; **Goldberger–Wise 5D derives `v/M_P=2e-17` & `m_e=10^-23 M_P` from `O(1)` inputs** (`0.34, 0.83, 3.0`) |
| `E670` | [`experiments/E670_curved_spacetime_causal_set/`](experiments/E670_curved_spacetime_causal_set/) | Curved-spacetime Candidate B stress test (Schwarzschild & de Sitter on GPU, `N=5120`) | **Curvature preserves `m^4` (`3.88 Schw / 3.91 dS`)** & Shapiro delay; narrow-box light bending hits `3.7 sigma` (`20%` of GR `2x` due to box diffraction) |
| `E680` | [`experiments/E680_highN_and_higgs_su2/`](experiments/E680_highN_and_higgs_su2/) | High-`N` continuum scaling (`N=2048..12288`) + Higgs/`SU(2)` causal links on GPU | Weyl & EM converge cleanly (`s^2 ~ N^-0.47`, `<sigma_z> -> -0.968`); **`SU(2)` gauge invariance exact (`3.74e-16`)** with Higgs `m^4` (`p=3.93`) |
| `E690` | [`experiments/E690_triality_3gen_audit/`](experiments/E690_triality_3gen_audit/) | Exact $\mathbb{R}\otimes\mathbb{C}\otimes\mathbb{H}\otimes\mathbb{O}$ `Spin(8)` triality 3-generation audit | **`SU(3)_c` acts identically on `(Psi_+, Psi_-, V)`, but `so(8)` `U(1)` splits `(+-1/2, +-1/6)` vs `(0, +-1/3)`** — proving `3` SM gens need external `C x H` |
