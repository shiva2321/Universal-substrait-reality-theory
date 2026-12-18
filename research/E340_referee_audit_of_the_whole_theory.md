<a id="e340"></a>
## E340 — Referee audit of the whole theory: weak links, ranked (2026-12-14)

*Standalone entry; block E340–E349 / r345–r354. Thread "Audit the whole theory for weak links". Supporting entry: [E341](E341_typed_inputs_and_rerun_ledger.md) (typed-input ledger and a re-run of 80 scripts). Script: [`r345_independent_spot_checks.py`](r345_independent_spot_checks.py). I did not edit any other thread's section; THEORY_CURRENT.md gets one change-log line.*

**Question (Shivam, relayed).** "I know there are many inconsistencies." Read `THEORY_CURRENT.md` in full as a sceptical referee. List contradictions between sections, claims stronger than their evidence, inputs typed from memory that need checking, places where version A and B are mixed, and the pieces a real physics referee would demand. Rank by severity, suggest fixes or next experiments.

**Method.** (1) Read all 551 lines of THEORY_CURRENT.md and the entries behind the headline claims (E55, E80, E141, E150, E160, E180, E191, E250, E271, plus the scripts `late_data.py`, `lam_bench.py`). (2) Recomputed about 30 quoted numbers from scratch (r345). (3) Looked up the typed inputs that carry weight (E341). (4) Re-ran the 80 scripts r76 to r279 in a scratch copy and diffed against the saved results: 55 reproduce (46 identical, 9 differ by roundoff, noise or flags), 21 are long jobs that did not finish in the time box, 4 need packages or data I did not have (E341). Everything I did not check is listed at the end.

**What I did not find.** No arithmetic error in any number I recomputed (Koide, QED shift, wall, kappa of pion/kaon/proton, the Λ size, ΔN_eff, the 4-volume, the E252 era constants). The DESI DR2 table, the LEP electron-size limit, the DESI neutrino limits, Sumino's condition and the GW-memory stack all match their sources. **The weak links are not typos. They are scope, framing, and a split between the two candidates.**

---

### Verdict in one paragraph

The numbers hold up; the story built on them is weaker than its labels say. After 100+ entries the literal thesis (a fluid's dynamics *is* gravity and quantum behaviour) has only negative results; what survives is "GR written in medium words" (which explains nothing GR does not) plus two candidate substrates that each carry a different set of costs, and the evidence for the leading candidate is not all about that candidate. The one "firm" mass result is the standard MIT bag model and does not touch the unsolved masses (leptons). The only near-term test can kill A but cannot support B. None of this means the work is wasted: the negative results are real and several are sharp. It means the document should say what it has, which is a **constraint map**, not "the current theory".

---

## Ranked weak links

Severity: **C** = the headline cannot be defended as written; **M** = a conclusion is weaker than its label; **D** = inconsistency or stale number that a reader will trip on.

| # | Sev | Where | Problem in one line | Fix (cost) |
|---|---|---|---|---|
| C1 | C | §0, §1, title | The literal "fluid = gravity / QM" claims are all negative; the positive content is renamed GR | Retitle and add a 6-line "what is positive, what is negative" box (1 h, no compute) |
| C2 | C | §0 "two candidates" | A and B are not two coherent pictures; the evidence is split by sector, the thermodynamics evidence is A-type, quantum needs A, matter and time lean B | Write the A/B dependency matrix into §0 (below), then decide (1 h) |
| C3 | C | §0 item 5, §1, E190–E193 | "Firm: mass = trapped energy under the medium's pressure" is the QCD bag model with one new equivalence-principle remark; "the medium's B" means three unrelated scales | Demote the label; say which B is which (30 min) |
| C4 | C | §4, §9 | Nothing the theory predicts differs from GR+SM within reach; the one near-term test is one-sided | List the pre-registered discriminating predictions with numbers, or say there are none (1 h) |
| M1 | M | §0, §1, §5 | Several "[proved]" lines hold only inside an ansatz, and §0 drops the ansatz | Put the scope in each theorem line (1 h) |
| M2 | M | §0 B paragraph | "B keeps no tuned number for its waves" rests on 1+1 D / 3+1 D-massless toys extrapolated 21 to 60 orders; the swerve (118 orders) is open | Derive the m³ law; redo the swerve bound (2–4 days) |
| M3 | M | §0, §9, E250–E255 | Dark-energy verdict is robust for the simple model, fragile at the Δχ² 4–9 cut; the "size success" is an exponent only | Re-score with full covariance and a CMB prior; restate the size claim (1 day) |
| M4 | M | all | At least 9 corrections or retractions in two days; independent verification only covered r57–r75 | Done here for r76+ (E341); keep a retraction ledger (30 min) |
| M5 | M | §8 | Missing pieces a referee will demand (dark matter, Standard Model content, fluid/gravity duality, G as input, cosmology borrowed) | List them as open problems 13–21 (30 min) |
| M6 | M | §0 A paragraph, E270 | A's two "independent" arguments are one argument; its escape routes are not stated; E270's "absorbed premises" hold only on B | Reword; add the escape routes (30 min) |
| M7 | M | §0 B paragraph | B is a kinematic sprinkling: nothing makes the causal set manifold-like (Kleitman–Rothschild), and the consolidation dropped the repo's own earlier weak-point list | Add B's dynamics problem as B's first cost (30 min); then decide whether any dynamics is worth testing |
| D1 | D | §9, E235, §0 | Stale or inconsistent numbers and cross-references | List below (15 min) |
| D2 | D | §1 thermodynamics, E211 | The medium's own thermodynamics is never confronted: KSS value is 60 orders above the allowed viscosity | One paragraph, one number (30 min) |
| D3 | D | §0 Koide | The pair-coincidence arithmetic multiplies two numbers that E175 says are not independent | Quote one number (15 min) |

---

### C1. The literal thesis is falsified; the positive content is a renaming

**What the document says.** Title "Space as a medium: the current theory"; §0 Firm item 1: gravity can be written exactly as flow + clock rate + texture.

**Why it is weak.** The project's own results say: a conserved fluid cannot make a mass's gravity (E55); density and flow cannot carry gravitational waves (E56); the flow and clock are constraint fields, not fluid variables (E150); one flow cannot carry two masses so a non-fluid texture is required (E151); a classical local fluid cannot be the origin of quantum behaviour (E110); a fluid at rest cannot supply the confining pressure (E192); the medium must be almost frictionless (E211). Each is a good, checked negative result. What is left positive is the ADM (3+1) form of GR read in fluid words, which §0 itself says "explains nothing that GR doesn't". On B the "flow" is a gauge choice (a slicing), so even the words are empty. The nearest exact fluid-gravity dictionary in the literature, the fluid/gravity correspondence (Bredberg–Keeler–Lysov–Strominger 2011, Rangamani 2009) and the membrane paradigm, is not discussed in THEORY_CURRENT at all (only the comparison note and the first agenda mention it).

**Fix.** Retitle "Space as a medium: what survives, what is ruled out". Add a box to §0: *Positive:* GR in medium variables (known), Madelung exactness for one particle (known), thermodynamic gravity on isotropic random substrates (Jacobson 1995, extended). *Negative:* the six results above. Add one paragraph on fluid/gravity duality: what it gives (exact Navier–Stokes from a Rindler horizon, η/s = 1/4π) and why the project's dictionary is a different one.

### C2. A and B are not two pictures; the evidence is split by sector

§0 presents A (rest frame) and B (causal set) as two candidates "each with one unresolved cost". Reading the entries one sector at a time, each sector needs a different one:

| Sector (entry) | Needs a rest frame (A) or none (B)? | Note |
|---|---|---|
| Gravity as a *physical* flow (E55 theorem 2, E58 drag, E60 aether couplings) | A | on B the flow is a slicing choice |
| λ = 1 and c_gw = c from "no preferred now" (E150) | derived on B's symmetry | A must tune c₁ + c₃ ≈ 0 to 10⁻¹⁵ (E60, E235) |
| Matter with E = mc² on one light cone (E61, E80) | B by symmetry | A needs species speeds equal to 10⁻²³ |
| Pressure from a vacuum-like state, ρ + P = 0 (E192) | Lorentz-invariant stress, B-like | a fluid at rest fails by 12 orders |
| Thermodynamic gravity: isotropic area law, horizon temperature, Crab photons (E52, E57, E59, E90) | **computed on spatial lattices (A-type)** | no equivalent area-law calculation on a causal set appears in THEORY_CURRENT |
| Quantum: relaxation to the Born rule, non-local flow (E203) | needs a preferred frame (A) | Dürr et al. foliation for B untested |
| Relational time (E235) | fits B | removes the case for A's absolute time |
| UHE photons (E141) | A-specific test | B predicts nothing here |
| Dark energy √N size (E182, E255) | B-specific | dynamics fails; Λ is an input in both |
| Swerve (E81) | B-specific cost, ~118 orders | "not re-derived; still open" |
| Why the causal set is 4-D manifold-like at all (LAB_NOTEBOOK E33, E37; Kleitman–Rothschild) | B-specific; **not mentioned in THEORY_CURRENT** | the repo's own audit says the proposed cure "is not established"; every B test so far *sprinkles* points into a given spacetime |
| Wave heating (E82, E180, E181) | B-specific | resolved only in toys (see M2) |
| Redshift "as the medium's motion" (E210) | A language | on B it is GR expansion |
| Ring of folds on a hidden circle (E70–E75, E170–E175) | lattice medium with an extra direction | not defined for B |

The thermodynamic pillar is the sharpest case: one of the two halves of Shivam's original question (fluid dynamics **and thermodynamics**) is shown only on spatial substrates, and the candidate the document calls stronger is the spacetime one.

**Fix.** Put this matrix into §0. Then the document can say honestly: "no candidate covers gravity, matter, thermodynamics and quantum together; each sector currently picks a different one". Next experiment (cheap): repeat E59/E90's isotropy and Unruh-temperature test on a 3+1 D sprinkling (older causal-set scripts r19/r24 exist).

### C3. "Firm: mass as trapped energy under the medium's pressure" is the MIT bag model

**What the document says.** §0 Firm item 5; ~99.9 % of everyday mass "is already a pressure-balanced trap"; "with the proton mass as the only input" the bag gives 0.88 fm.

**Why it is weak.**
1. The bag, its boundary condition, x = 2.043 and the 3/4–1/4 split of the energy are the 1974 MIT bag model (Chodos, Jaffe, Johnson, Thorn, Weisskopf). The proton result is therefore established QCD phenomenology, not a result of the medium theory. E190–E193 add one new thing: the confining pressure must be vacuum-like (ρ + P = 0) or weight and inertia split by ≥ 50 %.
2. "Only input M_p": E191's own table shows the 0.88 fm uses Z₀ = 1.84, "the usual fit value", and that without it the radius is 1.25 fm (49 % off the charge radius). The B^(1/4) that M_p implies is 125 MeV against the 145 MeV that fits the hadron spectrum. The pressure map is 1–2 orders off.
3. **"The medium's energy density B" means three unrelated things in the document**: (145 MeV)⁴ for the proton (that is the QCD vacuum, a Standard-Model object), (2.4 meV)⁴, the dark-energy density, for the coincidence bag (E191 D), and the Planck-scale ρ_c of the bounce (E64). The theory derives none from another; E171 says the QCD scale needs one input anyway.
4. The masses that are the actual puzzle, the leptons and quarks, are exactly where the mechanism fails (3 to 7 orders, one wall, E271). §0 calls the item "firm" and "consistent with every measurement checked" in the same paragraph block.

**Fix.** Relabel: *[established: MIT bag] + [new: vacuum-like pressure required for weight = inertia, E192]*. State which B is the medium's. Drop "only input" or add "plus the fitted Z₀".

### C4. Nothing predicts a difference from GR + Standard Model within reach

§9: every candidate signal other than UHE photons is 14 (time of flight), 26, 31, 32 and 66 (GW dispersion) orders below reach. Dark-energy steadiness and GW memory were each on the "tests that could still decide" list and each has been removed (E255, E204). What remains is the UHE-photon test, which is one-sided: a high proton fraction plus a strict photon limit kills A; the opposite outcome leaves A where it was and says nothing about B. If A dies, B has no near-term prediction. The scorecard's positive rows are "consistency" rows (GR's numbers re-expressed) or passes of the project's own toys against textbook numbers; the discriminating rows are kills of the project's own earlier toys.

**Fix.** Add to §9 a table of "what would falsify B", with numbers, or state that there is none in reach. The honest status is "reformulation programme with a constraint map", which is a legitimate thing to be.

---

### M1. Status labels run past their scope

- **E55 theorem (§1, §0, §5.1).** The proof is for a *steady, barotropic, irrotational, force-free, spherically symmetric* medium whose *acoustic metric has conformally flat spatial slices*. §1 says "A conserved fluid cannot make a mass's gravity [proved]". That is closely related to what is known about acoustic metrics (Visser; Barceló–Liberati–Visser: they do not obey Einstein's equations in general); the broad sentence is not what was shown.
- **E150 λ = 1 [proved, linearised].** The nonlinear uniqueness step is cited from Hojman–Kuchař–Teitelboim (E150 says so), and the symmetry it assumes ("no preferred now") is B's, not A's.
- **E151 "the texture has 0.9–6 % attached".** The number is an upper bound over a family of flat slicings, and that is a gauge choice; that two-body spatial slices are not conformally flat is a known GR fact. The statement "texture required" is the ADM statement that you need a spatial metric.
- **Theorem 10i "[established bound + computed]": M c² R ≥ κħc, κ ≈ 2.** The same item cites the pion (κ = 0.47) and kaon (1.40), which beat it. It is a bag-and-soliton heuristic, not a theorem. (My check: κ for π⁺, K⁺, p is 0.47, 1.40, 4.00 with charge radii; those are charge radii while the wall uses the rms radius of the confined quanta, and the electron limit is a contact-interaction scale. Direction of the conclusion is unchanged.)
- **Scorecard "pass" rows.** "Direction dependence (random substrate) 0 within ±1.5 %" against a bound of 10⁻⁹ is a symmetry/central-limit argument, not a numerical pass; the numerics are 7 orders weaker than the bound.

**Fix.** One scope clause per theorem line; relabel 10i "bag-class bound".

### M2. B's wave cost: rescued in toys, extrapolated far

E180's rate law, s²/t = 0.26 m³ (Planck units), is fitted over m = 0.01 to 0.1 (one decade; fitted exponent 3.09, local slopes 2.91–3.07) in a 1+1 D scalar and extrapolated to the electron (m ≈ 4×10⁻²³) and 8×10⁶⁰ Planck times: 21 orders in mass, 60 in time. E180 itself says "I have no derivation of the m³ law" and "orders of magnitude at best", and shows that m⁴ would move the electron from 10⁻⁷ to 10⁻²⁸. If the exponent were 2 the electron figure would be about 10¹⁵ (my arithmetic from E180's own numbers). E181's 3+1 D result is a massless *sourced* scalar extrapolated 40 orders. §0 summarises this as "B keeps no tuned number for its waves". Meanwhile the swerve estimate (118 orders, Kaloper–Mattingly) is listed as "not re-derived; still open", which is a bigger number than any cost A carries.

**Fix (in order of value).** (a) Derive or bound the m-exponent analytically (E180's own item 3). (b) Re-derive the swerve diffusion constant on a sprinkling numerically in 1+1 D and 3+1 D; the causal-set literature treats the swerve strength as a free parameter, so state the natural value and the bound. (c) A 3+1 D massive-scalar propagator run. Until then write "B has no *known* tuned number for scalar waves in two toys".

### M3. Dark energy: robust where it kills, fragile at the cut, and the "size success" is an exponent

- **Pipeline check (r345 F).** I ran the repo's `late_data.py` on its own. The 13 typed DESI DR2 numbers match Table IV exactly. With flat ΛCDM it gives Ω_m = 0.307 (χ² 711 for 1580 SNe + BAO). A DESI-like w₀wₐ point scores Δχ² = −6.4 and the best w₀wₐ on a grid −8.9, in the right range of the published preference. So the pipeline is sane and a Δχ² of 800–1000 for the simple everpresent Λ is not an artefact.
- **Fragile at the cut.** The pipeline uses diagonal supernova errors only, keeps 114 duplicate rows (7.2 %), has no CMB and no supernova covariance; the SN χ²/N is 0.44, so the diagonal errors are bigger than the scatter while the dropped smooth systematics would go the other way. The net sign is unknown. A verdict of "none of 3×10⁷ histories within Δχ² 4 (best 5.9)" (E253) is inside that uncertainty. Also, the data themselves prefer a non-ΛCDM shape by Δχ² ≈ −6 to −9 here, so "close to ΛCDM" is the wrong target; "inside the data's allowed envelope" is the right one.
- **The size "success".** 1/√V = 2.41×10⁻¹²² vs Λℓ_P² = 2.85×10⁻¹²² (ratio 1.18) reproduces. But the same 1/√V against ρ_Λ/ρ_P (1.1×10⁻¹²³) is off by 21 (it is 8π), the 4-volume convention moves it by 1.6–2×, and α (the coefficient) is free. The honest statement is "the exponent −122 is natural"; a 15 % match is a coincidence of conventions.

**Fix.** Re-score the E253 top variants with the Pantheon+ covariance (public data release on GitHub) plus a CMB θ* prior and a w₀wₐ-allowed envelope; restate the size claim as an exponent.

### M4. Verdict churn: nine corrections in two days

Retractions or corrections already inside the document: E57 Poisson kill withdrawn (E59); E80 "most probable" retracted (E81); E82's 10²⁰ cost superseded (E180); E182's 10⁻³³ too strict (E250); E140's η −0.83 → −0.67 (E141); E120's "45 events" optimistic (E204); E261's "exact group ratio" too pessimistic (E273); E174's reason corrected (E274); E150's combination law corrected (by E151). That is normal for fast exploratory work and the corrections are honest. It means any single "ruled out" is provisional until independently re-run, and the existing verification note stops at r75. **I re-ran the 80 scripts r76 to r279 in a scratch copy (E341): 55 reproduce, none with a changed physical number; 21 long jobs did not finish, and they include B's wave tests and the dark-energy histories, so those are the next thing to re-run overnight.** One latent bug turned up (r278's θ grid contains both 0 and 2π, so a printed threshold depends on roundoff; the physics is unaffected).

### M5. Pieces a physics referee will demand that the document does not have

1. **Dark matter.** The word appears once in THEORY_CURRENT (bounce thread). The CMB "pass" uses Planck's ΛCDM parameters, which include 26 % cold dark matter the medium does not supply. Rotation curves, lensing and the bullet cluster are not addressed.
2. **Standard Model content.** SU(3)×SU(2)×U(1), chirality and parity violation, quark masses, W/Z/Higgs masses, CKM and PMNS mixing, α. EM is a classical Gauss-law toy (E202); thirds need a typed Z₃ lock and the "3" (E201).
3. **No elementary mass derived.** Leptons: one wall (E271). Quarks, W, Z, Higgs: not attempted. Koide stays an input.
4. **No dynamics for B and no interacting quantum field theory on it.** E181 is a massless sourced scalar; spin ½, spin 1, interactions, renormalisation are untested (the document says so; it matters because B is the favoured candidate).
5. **Quantisation of the texture**, graviton loops, renormalisability, black-hole information.
6. **Fermions in 3+1 D** on a lattice: doubling and chirality (E170 is a 1D chain).
7. **G is an input.** Jacobson's G fixes the spacing (≈ 3 ℓ_P); the spacing is not predicted.
8. **Cosmology is borrowed.** Hot big bang, BBN, recombination, ΛCDM growth are all taken from standard cosmology; E210 "passes" only in that sense.
9. **Fluid/gravity duality and the membrane paradigm** (see C1).

**Fix.** Add them as open problems 13–21 in §8 so the list of what is missing sits next to what is found.

### M6. A's costs: one argument, stated as two; escape routes not shown

§0 says the rest-frame substrate "is now disfavoured by two independent arguments". The tuning of species speeds to 10⁻²³ (E80, RG running) and the one-loop leak (E160) are two faces of the Collins–Perez–Sudarsky–Urrutia–Vucetich argument (E160 quotes it; E80 uses the same one-loop flow). E160's own limits: a Yukawa stand-in coupling, a 1D test. The standard escape routes sit in the lab notebook table (Lorentz invariance as a low-energy attractor, Chadha–Nielsen 1983, "partial: only logarithmic"; supersymmetric protection, Groot Nibbelink–Pospelov 2005, "speculative") but are absent from THEORY_CURRENT; the RG exponent γ ≥ 1.2 in E271 is marked "[guess, from memory]". Also E270's "5 absorbed" kills (undragged medium, Galilean matter, ...) are absorbed only if the rest frame is dropped, i.e. on B; on A they still stand.

**Fix.** "One argument (Lorentz-violation leak), shown two ways." Add the escape routes with their own cost.

### M7. B has no dynamics, and the consolidation lost the older list of weak points

Every B calculation (E81, E82, E180, E181, E234) sprinkles points into a spacetime that is already there. Nothing in the document makes a causal set grow into a 4-D manifold; most random orders do not look like space (Kleitman–Rothschild), and the repo's own audit (r27, E37) says the cure proposed in r24 "is not established". The notebook's synthesis (LAB_NOTEBOOK around line 1555) listed four weak points in October: no 4-D dynamics of its own, no new number derived (α, masses, mixing angles are inputs), real particles not derived (spin ½, chirality, three generations), quantum mechanics assumed. THEORY_CURRENT carries the second to fourth in other words but not the first, and B is the candidate it favours. Two of A's problems (rest-frame tuning, UHE photons) are quantified; B's biggest structural problem has no number at all, which is why it can look cheaper.

**Fix.** Put "no dynamics for the sprinkling (Kleitman–Rothschild)" first among B's costs in §0 and mention that a sprinkled causal set is kinematics, not a theory. Worth testing: whether any known growth rule (transitive percolation, sequential growth) gives a manifold-like set without tuning; the literature says no for the simple ones.

---

### D1. Inconsistent or stale numbers and cross-references

| Where | Problem | Right value |
|---|---|---|
| §0 item numbering | two items numbered "5." | renumber |
| §9 A, UHE | "42× below the prediction" (uses E140's η = −0.83 and limit 0.020) while §0 and E141 say 45× (η = −0.67 vs 0.0149) | 0.67/0.0149 = 45.0; 0.67/0.020 = 33.5; 0.83/0.020 = 41.5; pick one pair |
| §4 row 263 and §9 vs §0 and E141 | §4 and §9 quote the limit |η| < 0.020; §0 and E141 use 0.0149 ("0.015") | E141's 0.0149 (5σ, and only in Auger's alternative scenario) |
| §9 B bullet | still says "at every epoch, 30 to 60+ orders" (E182) before the correction; §7 line "restless at nucleosynthesis" likewise | move behind a "superseded" tag |
| E235 closing table | lists "dark-energy dynamics (E182)" as a deciding test | removed by E255 |
| §4 row 273 | E182 numbers kept in the table body, flagged "superseded" | fine, but mark the row |
| §0 "Ruled out" | "two independent arguments" | see M6 |
| §0 A paragraph vs §4 row 263 | "ruled out ... if the highest-energy cosmic rays include protons" vs "if Einstein's picture already predicts a photon fraction above ~3×10⁻⁴ at 10 EeV" | the same condition in two phrasings (E141: f_GR = proton fraction × photon yield); state it once |

### D2. Thermodynamics of the medium itself is never confronted

E211 says the medium has η ≲ 10⁹ Pa·s (GW170817; my check of the Hawking damping formula: η = 10⁹ Pa·s damps a GW amplitude by 7.7 % over 40 Mpc) and calls it "a frictionless open ocean". The same entry quotes the Planck-scale KSS value 2×10⁶⁹ Pa·s [rough]. A Planck-density quantum fluid near KSS is therefore 60 orders too viscous; the medium must be far from the KSS bound, or not couple as Hawking's fluid. Also, "thermodynamics = gravity" in the project is the entanglement-area route (E52, E90); the medium's own temperature, entropy, and second law are never tested.

### D3. Koide arithmetic

§0 gives "a family of 90 relations 1.3×10⁻³" and "the pair roughly 10⁻⁷ to 10⁻⁸". E175 says Q and δ "are not independent". The pair figure multiplies the two. The families were chosen by the analyst ("people tried more", E260). Also "QED dressing shift +1.15×10⁻³ for any cutoff": my one-loop recomputation gives +1.16×10⁻³ at 1 GeV, +1.18×10⁻³ at M_Z, +1.33×10⁻³ at 10¹⁶ GeV (truncated one-loop, grows with the log), and +1.26×10⁻³ from the published M_Z masses. All are > 200σ of the pole Q's error, so the kill stands; "for any cutoff" is the first-order statement.

---

## What the document gets right (so the fixes are in proportion)

Each of these reproduced or checked out: the Koide numbers (Q = 0.6666645 ± 0.0000051, u² = 1.999987, δ = 0.22222 vs 2/9, m_τ = 1776.969 MeV +0.43σ); the QED-shift kill; κ of the pion, kaon and proton; the 4-volume 1.7×10²⁴³ and 1/√V; ΔN_eff = 4.40; the E252 era constants 2.725 and 1.812; Sumino's α(m_τ) = α_F/4; DESI numbers; the LEP 2.8×10⁻¹⁹ m limit; the DESI neutrino limits 0.0642 and 0.163 eV; the GW-memory stack (SNR 0.89, ~166 events). The project's habit of flagging "[guess]", "typed" and "toy" in the entries themselves is why most of the issues above could be found from inside the repository. The fixes are mostly in how §0 summarises the entries, not in the entries.

## Ranked next experiments and edits

| Rank | Item | Cost | Why this rank |
|---|---|---|---|
| 1 | Rewrite §0: retitle, positive/negative box, A/B matrix, "no discriminating prediction in reach" | 2 h, no compute | fixes C1, C2, C4 and most D items at once |
| 2 | Swerve bound on a sprinkling, numerically (1+1 D then 3+1 D), natural value vs bound | 2–4 days | B's largest open number (118 orders) |
| 3 | Isotropy + Unruh-temperature test of the E59/E90 type on a 3+1 D causal set | 1–2 days | closes the thermodynamics-on-B gap (C2) |
| 4 | m-exponent of the E180 law (analytic or small-m run) and one 3+1 D massive-scalar propagator | 2–3 days | M2 |
| 5 | Re-score the E253 variants with Pantheon+ covariance, a CMB θ* prior, and the data envelope | 1 day | M3 |
| 6 | Replace "firm" bag claim by the labelled version; state the three B scales | 30 min | C3 |
| 7 | Add open problems 13–21 (M5) and the fluid/gravity paragraph | 1 h | referee-readiness |
| 8 | Keep a retraction ledger and re-run scripts per release | 30 min | M4 |

Not worth doing now: more lepton-mass routes (the wall and the 16-bit Koide target are already the content), more dark-energy variants for B (E255 is a verdict), more string work.

## Plain English

- **The numbers are fine. I recomputed about 30 of them and re-ran the scripts; I found no arithmetic mistakes.** The problems are in how the results are summed up at the top of THEORY_CURRENT.md.
- **The original idea (space is a fluid and gravity is its flow) mostly failed.** What is left is "GR written in fluid words", which is true but not new, and two possible substrates.
- **The two substrates are not both complete.** Gravity-as-flow and the quantum rule want a preferred frame (A). Matter, one speed of light and time want none (B). The thermodynamics proof was done on a spatial lattice (A-type), but we call B the stronger one.
- **"Mass = trapped energy" is the old MIT bag model.** It works for protons because QCD works. It does not explain the electron, the muon, the tau or the quarks, which is where the real puzzle is.
- **Nothing tests it yet.** The only test within reach (cosmic-ray photons) can kill A but cannot confirm B.
- **Fix first:** rewrite the top summary to say what is found, what is ruled out, and that A and B each only cover some sectors. Then compute the swerve bound and the causal-set thermodynamics test for B.

## Status

Arithmetic checks **computed here (r345)**; typed inputs **looked up** (E341); script re-run **computed here** (E341); the severity ranking and the A/B matrix are **judgement from the entries**, each line names its source. Not checked: the figures; scripts r1–r75 beyond the earlier verification note; E52–E75 internals; Pantheon+ full covariance; any of the other threads' work from this evening (Koide principle, electron mass via coupling, dark-energy size, chemistry clues, known anomalies, forces).

**Files:** [`r345_independent_spot_checks.py`](r345_independent_spot_checks.py) (about 1 s), results [r345](results/r345_independent_spot_checks.txt); [E341](E341_typed_inputs_and_rerun_ledger.md).
