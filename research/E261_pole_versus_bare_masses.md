<a id="e261"></a>
## E261 — Koide holds for the dressed (pole) masses: a high-scale relation would miss by 226σ (2026-12-14)

*Standalone entry; block E260–E269 / r265–r274. Thread "Find a route to lepton masses". Tests the Sumino-type route.*

**Question.** The relation Q = 2/3 holds to 5×10⁻⁶ for the *pole* masses. If a mechanism of the medium fixed a Koide-type pattern at the grain scale, the electromagnetic dressing on the way to the pole would change it. By how much, does it depend on the cutoff, and how exactly would a cancelling family-gauge sector have to work?

**Method (r266).**
- Cut-off QED: m_bare,i = M_i[1 − (3α/2π) ln(Λ/M_i) − cα/π]. The Λ-dependent part is the same for every flavour and drops out of Q, so Q(bare) − Q(pole) = (3α/2π) Σ_i (∂Q/∂ln m_i) ln M_i, a fixed number.
- Checked with MS-bar masses at m_τ, 1 GeV and M_Z (one-loop pole-to-MS-bar relation, α run with the charged leptons and quarks) and with published MS-bar masses at M_Z (Xing–Zhang–Zhou 2012, typed from memory).
- A cancelling term of the same ln M_i form with relative strength f: Q(pole) − 2/3 = (1 − f)·shift.

**Results (computed here).**
- **The shift is +1.15×10⁻³ at first order, 226 times the measurement precision, for any cutoff above m_τ.** MS-bar values: Q(m_τ) = 0.66785 (+1.19×10⁻³), Q(1 GeV) = 0.66784, Q(M_Z) = 0.66792 (+1.26×10⁻³); the published M_Z masses give 0.66793, the same size and sign. A crude resummed cut-off version gives +1.2×10⁻³ to +1.9×10⁻³ up to the Planck scale.
- So a pattern with Q exactly 2/3 at the grain would show Q = 0.66667 + 0.00115 at the pole, 226σ too high; conversely pole-level Koide needs a UV value Q_UV = 0.665517, not a simple number.
- **A cancelling family-boson contribution must have f = 1 within 0.44 %** (5.1×10⁻⁶ / 1.15×10⁻³).
- Size of the dressing for a cutoff of 1 TeV: 5.0 % (e), 3.2 % (μ), 2.2 % (τ); at the Planck scale 18 %, 16 %, 15 %. The flavour-dependent part, which is what matters, is 2.84 % at every cutoff = (3α/2π) ln(m_τ/m_e).

**Plain English.**
- **Koide is a statement about the finished, dressed masses.** If you set up a neat pattern at the smallest scale and let the electromagnetic cloud around each lepton form, the pattern is spoiled by about one part in a thousand, which is 200 times worse than the measurement allows.
- **Two ways out.** (1) The relation lives at the pole, i.e. in the *total* trapped energy including the particle's own field. This matches the medium's "mass = total trapped energy" (E61, E190), and costs nothing, but it means the relation cannot come from a grain-scale Yukawa-like pattern. (2) A family gauge sector (Sumino 2009) cancels the dressing, which needs its coupling tied to α to 0.4 %. Only an exact group-theory ratio could do that.
- **Not done.** The repository's own check of the cancellation (E51, r56) is an identity by construction; a real one-loop calculation of the family-boson self-energy was not done here (a big separate job, since the family bosons connect different flavours).

**Status:** shift **computed here and cross-checked against published running masses**; cancellation tolerance **computed here**; family-boson cancellation itself **open**.

**References:** Sumino, PLB 671, 477 (2009) and JHEP 0905, 075 (2009); Xing, Zhang & Zhou, PRD 86, 013013 (2012); Gray et al. (one-loop pole to MS-bar); E51 (r56), E260.

**Files:** [`r266_pole_vs_bare_masses.py`](r266_pole_vs_bare_masses.py) (a few seconds), results [r266](results/r266_pole_vs_bare_masses.txt), figure ![E261](figures/r266_pole_vs_bare_masses_overview.png)
