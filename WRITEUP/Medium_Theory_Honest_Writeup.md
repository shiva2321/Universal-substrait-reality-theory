# Is Space a Medium? An Honest Status Report Through `E690`

**Author:** Shivam Prajapati — Independent Researcher (BSc in Computer Science, University of Prince Edward Island, Canada). Mathematical derivations, Python/PyTorch GPU simulations, and literature checks were developed iteratively with Claude (Anthropic) and Gemini (Google) under the author's direction and critical review.  
**Milestone:** Complete through `E690` (18 December 2026; not peer reviewed; negative results reported prominently).  
**Full Monograph PDF:** [`preprint/v3/Space_as_a_Medium_Complete_Monograph.pdf`](preprint/v3/Space_as_a_Medium_Complete_Monograph.pdf) | **Full Report:** [`../FINAL_RESEARCH_REPORT.md`](../FINAL_RESEARCH_REPORT.md)

---

## 0. The Guiding Idea and the Short Answer After 690 Steps

**The core intuition that launched this project:**
1. **Unification Intuition:** Space is a physical medium whose fluid mechanics, thermodynamics, and General Relativity are ultimately three faces of the same underlying behavior.
2. **Emergent Gravity:** Gravity is not a separate fundamental force, but a byproduct of the medium's own interactions and behavior.
3. **Relational Time:** Time is not an independent background river or substance; it is simply a language and measuring concept comparing change in one physical thing against change in another.

Starting from that three-part intuition, every downstream topic — particle masses, Koide ratios, dark matter, quantum nonlocality, ultra-high-energy cosmic rays, 3+1D causal sets, chirality, and division algebras — grew organically out of testing what that picture actually forces or rules out (`E0–E690`).

**The honest verdict after 690 steps:**
1. **Literal "space is an ordinary fluid and gravity is its flow" fails (`E55, E56`).** Every simple mechanical fluid rule we tested failed either Newton's $1/r^2$ attraction or transverse gravitational waves. What *does* hold exactly is a dictionary: General Relativity in $3+1$ ADM form splits cleanly into a **flow** ($N^i$), a **clock rate** ($N$), and a **stretchy texture** ($h_{ij}$) (`E60`). That dictionary is standard GR in medium words, not new physics.
2. **Horizon thermodynamics matches GR, provided the substrate is random (`E52, E59, E90, E410`).** Cubic crystals fail light isotropy (`17–33%`, `E0`) and horizon area isotropy (`27%`, `E52`), whereas geometry-matched Poisson/hyperuniform substrates pass (`<0.5%`, `E59`). Fluid–gravity duality (`eta/s = 1/(4pi)`) holds strictly at horizons as a strongly coupled duality in the wave sector (`E410`).
3. **Relational time matches GR exactly (`E230–E235`).** Treating time purely as change compared against change recovers Solar System ephemerides (`2–8e-9`), Wheeler–DeWitt evolution (`4e-16`), and Tolman thermal time ($\beta = 0.016 \pm 0.012$) — removing any need for an absolute cosmic clock.
4. **Hadrons vs. leptons split sharply; Standard Model & cosmological constants remain un-derived.** Confined energy under vacuum pressure (`rho+P=0`, `M = 4BV`) reproduces MIT bags for protons/neutrons (`E190–E193`), whereas the same "trapped energy" picture fails electrons by $\ge 2.7\times 10^6$ (`E271`, killing knots, bags, loops, and holes). Warped 5D Goldberger–Wise domain walls recover $v/M_P = 2\times 10^{-17}$ and $m_e = 10^{-23}\,M_P$ from $O(1)$ inputs (`E660`), while Koide's $u^2=2$ (`E660`), $3$ fermion generations (`E690`), $1/\alpha \sim 52$, $a_0$, and $\Lambda$ stay open inputs.
5. **Two microstructures survive, with Candidate B pulling decisively ahead in `E600–E690`:** Candidate A (spatial rest-frame grain) survives mixed Auger cosmic-ray data (`E631`) only at `10^-23..10^-25` Lorentz fine-tuning; Candidate B (3+1D causal set) passes GPU checks across massive scalars (`m^4`, `E610`), Dirac/Weyl (`-0.968`, `E620, E650, E680`), `SU(2)`+Higgs (`3.74e-16`), curved $m^4$ (`E670`), and covariant Sorkin–Johnston Bell violations without a preferred time slicing (`E640`), leaving 4D selection (`E475`) and wide-aperture $2\times$ light bending (`E670`) as its main open boundaries.

---

## 1. Epistemic Labels: Derived vs. Computed vs. Typed In

Labels: **`[exact]`** algebra checked analytically/SymPy/`mpmath`; **`[computed]`** script numerics; **`[established]`** textbook physics; **`[typed in]`** inputs set by hand.

| Claim / Result | Status | Assumption / Caveat |
|---|---|---|
| GR in flow ($N^i$) / clock ($N$) / texture ($h_{ij}$) form | `[exact]` | ADM identity (`E60`). Consistent with GR, no new prediction. |
| Flow & clock are constraints; only texture waves propagate | `[exact]` | Conserved spherical barotropic fluid fails `1/r^2` + GWs (`E55, E56`). |
| Relational time recovers ephemeris & WdW clock dynamics | `[exact/computed]` | Favors timeless/causal-set view (`E230–E235`). |
| Horizon area isotropy `< 0.5%` on random Voronoi cells | `[computed]` | Cubic lattice fails `27%` (`E52, E59`); clears Crab bound $a \le 43\,\ell_P$. |
| MIT bag $M=4BV$ with weight $=$ inertia under $\rho+P=0$ | `[exact/established]` | Real for nucleons (`E190–E193`); ordinary fluid pressure breaks equivalence by `>= 50%`. |
| Goldberger–Wise warped 5D derives $v/M_P = 2\times 10^{-17}$, $m_e = 10^{-23}M_P$ | `[computed]` | Uses `O(1)` bulk parameters `(0.338, 0.831, 3.0)` (`E660`); 3 generations still input. |
| 3+1D GPU retarded causal-set fields ($m^4$, Dirac, Weyl, $\mathrm{SU}(2)$, curved) | `[computed]` | Cleared `E610–E680`; narrow-box `E670` bending hits `~20%` of GR `2x` due to diffraction. |
| Covariant Sorkin–Johnston QFT (`0.00` spacelike commutator, Bell $2\sqrt{2}$) | `[computed]` | Zero preferred frame (`E640`); single-outcome collapse & $N>1000$ SSEE open. |
| Octonionic $\mathbb{C}\otimes\mathbb{O}$ `Cl(6)` gives 1-gen `SU(3)` & exact charges | `[exact]` | Pure `Spin(8)` triality fails uniform `U(1)_Y` across 3 gens (`E650, E690`). |

---

## 2. What Is Typed In vs. What Failed (~40 Ruled-Out Ideas)

### Typed-In Inputs (Not Derived)
- **Standard Model & Flavour:** Quark/lepton masses, Koide $u^2=2$ (`E280–E288, E660` proved NOT an RG attractor), raw `1/alpha ~ 52` (`E330, E650`), and the integer $3$ for generations outside $\mathfrak{so}(8)$ (`E690`).
- **Cosmology & Spacetime:** Constant $\Lambda$ (`E250–E306`), dark matter (`E390–E392`), $a_0 \approx cH_0/(2\pi)$ (`E400, E530`), Newton's $G$ (`a = 0.6–6 l_P`, `E450`), parity orientation ($i\bar\sigma^\mu$, `E520`), and $3+1$ dimensions (`E470–E475, E491`).

### Summary of Key Refutations (`E0–E690`)
- **Fluid & lattice gravity:** Crystal vacua (`17–33%`, `E0`), superfluid-dent Yukawa (`E0`), barotropic flow gravity (`E55, E56`), elastic solids (`E150`), undragged masses (`E58`), resonance gravity (`E211`), simple SPARC rotation flows (`E370`), white-hole bounces (`3e-57 s` instability, `E62–E68`).
- **Leptons as confined energy (`E271` Compton wall):** Pressure bags (`E191`), Hopfion knots (`E220`), closed strings (`E245`), stressed grain clouds (`E267`), classical holes (`E430`), plus Arnold/cubic sound/Kitaev family ladders (`E431–E438, E510`).
- **Cosmology & constants:** Dynamic everpresent $\Lambda$ & ZAS Model 2 (`Delta chi^2 ~ 800–1000`, `E250–E306`), $q$-theory $P=0$ (`q=+0.50`, `E200`), void timescape (`Delta chi^2 = +6.4`, $8\sigma$ void, `E460`), entropy-growth DE (`E461`), tired-light CMB (`E210`), `E581` UHE photon silence (`1e-10` refuted by EBL photo-pion in `E600`), and `85 um` fifth forces (`E590`).
- **Couplings & Numerology:** Sakharov induced couplings (`E332`), `51.5 vs 53.0` (`32%` chance, `E550`), Vedic literal number claims (`4–83` orders off, `E540, E570`), six anomalies silence (`E320–E326`), and Koide RG attraction (`E660`).

---

## 3. Candidate A vs. Candidate B After `E600–E690`

- **Candidate A (Spatial Substrate with Rest Frame):** Remains unexcluded by Pierre Auger rigidity-limited mixed composition (`S1`) and IceCube 12.6-year neutrino bounds because Giant Dipole Resonance photodisintegration cancels the $p^4$ grain term (`<= 4.2e-17`, `E631`), whereas $\ge 20\%$ proton mixes fail Auger's `60–100 EeV` tail and $X_{\max}$. Carries steep radiative costs: `10^-23` species tuning (`E80`), `10^-16..10^-22` loop tuning (`E160`), `< 2.4e-25` spin-frame coupling (`E316`), and `c2 <~ 0.004` (`E324`).
- **Candidate B (3+1D Poisson Causal Set):** Cleared flat and curved 3+1D GPU propagator tests (`m^4` scalars, $\lambda\phi^3$, 2nd-order Dirac, shrinking-$L_p$ Weyl, Maxwell $A^\mu$, exact $\mathrm{SU}(2)$+Higgs, Shapiro delay, covariant SJ Bell `2.828` with zero preferred slicing; `E610–E680`). Remaining open barriers (`E700+`): wide-aperture GR `2x` light deflection, dynamical 4D selection over layered sets (`E475`), large-$N$ 3+1D SSEE area law (`E640`), single-outcome measurement collapse, and $\mathbb{C}\otimes\mathbb{H}$ 3-generation structure (`E690`).

---

## Where to Find Every Detail

- Complete technical monograph (`E0–E690`, 24-page PDF): [`preprint/v3/Space_as_a_Medium_Complete_Monograph.pdf`](preprint/v3/Space_as_a_Medium_Complete_Monograph.pdf)
- Complete Markdown report: [`../FINAL_RESEARCH_REPORT.md`](../FINAL_RESEARCH_REPORT.md)
- Complete experiment index (`E0–E690`): [`../EXPERIMENT_INDEX.md`](../EXPERIMENT_INDEX.md)
- Referee & self-audit records: [`../research/E340_referee_audit_of_the_whole_theory.md`](../research/E340_referee_audit_of_the_whole_theory.md), [`../audit/USRT_AUDIT_REPORT.md`](../audit/USRT_AUDIT_REPORT.md), [`../research/THEORY_CURRENT.md`](../research/THEORY_CURRENT.md)
