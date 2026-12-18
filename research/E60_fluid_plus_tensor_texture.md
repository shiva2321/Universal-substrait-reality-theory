# E60 — Flowing medium plus tensor texture: which waves, at what speed, and what the data allow (r65; agenda Q1 part 3, Q8)

*Date 2026-12-13. This is a standalone entry and is not merged into `LAB_NOTEBOOK.md`.*

*Numbering: r64/E59 belong to the direction thread (3D evenly spread substrate). E58 is the two-masses/spin thread.*

*Files:*
- *script: [`r65_fluid_plus_tensor_texture.py`](r65_fluid_plus_tensor_texture.py)*
- *results: [`results/r65_fluid_plus_tensor_texture.txt`](results/r65_fluid_plus_tensor_texture.txt)*
- *figure: [`figures/r65_fluid_plus_tensor_texture_overview.png`](figures/r65_fluid_plus_tensor_texture_overview.png)*

*The script runs in about 2 s and needs sympy, numpy and matplotlib.*

## Question

E56 showed that a medium made only of density and flow cannot carry the observed gravitational waves, so the substrate needs a symmetric-tensor "texture" γ_ij as well. Shivam asked to continue until the theory is definite. That raises four questions:

1. Does a fluid plus a texture carry GR's waves, and only those?
2. Do those waves travel at one shared light speed?
3. How much can the medium's own flow contribute to gravity?
4. What fixes the drain law?

## Method

The analysis is a linearised, helicity-by-helicity Fourier analysis (sympy). The general Galilean-medium Lagrangian is

`L = (K_ijK_ij − λK²) + ξ[(√γ R)⁽²⁾ + φ R⁽¹⁾]`, with `K_ij = ½(∂_tγ_ij − ∂_i n_j − ∂_j n_i)`.

- n_i is the medium's flow (the shift; see E53 and E58).
- φ is its clock-rate perturbation (the lapse; see E54).
- λ = ξ = 1 is GR in its 3+1 form (Arnowitt, Deser & Misner 1959).

The medium with a rest frame is then put in its general low-energy form, Einstein-aether/khronometric theory. Its four couplings are scanned against the data.

## Results

### P1. The flow and clock rate are what remove the extra modes (computed here)

- **The texture alone has 6 components.** Two of them are the + and × waves at ω = k. The other four (vector and scalar) are frozen ω = 0 modes, which grow linearly in time.
- **Adding flow and clock rate.** Add both as fields with no time derivatives of their own, then fix the spatial relabelling.
  - The vector sector's determinant is `k²`. It never vanishes, so there is no vector mode.
  - The scalar sector's determinant is `8k⁶ξ²(λ−1)`. It has no ω dependence, so there is no scalar mode.
  - The two tensor polarisations remain, at speed √ξ.
- **What this means.** The flow and clock rate found in E53–E58 are exactly GR's shift and lapse. They are constraint fields, not fluid fields. The flow obeys no Euler or Bernoulli equation, which is why E55 needed a "drain" and why E58 P6 found that a Bernoulli medium cannot make the clock dipole.

### P2. A medium whose clocks all tick together fails (computed here; standard result)

Remove the local clock-rate field (projectable Hořava gravity). A scalar mode then appears with ω²/k² = ξ(1−λ)/(3λ−1):
- for λ > 1 or λ < 1/3, it is unstable;
- for 1/3 < λ < 1, it is a ghost;
- at λ = 1, it is strongly coupled.

So the clock rate must vary from place to place, which agrees with E54.

### P3. How much may the medium's own flow gravitate? (computed here, using published formulas)

For the general rest-frame medium (Einstein-aether), GW170817 requires |c13| < 10⁻¹⁵. Setting c3 = −c1 exactly, sympy gives:
- α1 = −4c14
- α2 = −c14(2c14c2 + c14 − c2)/(c2(c14 − 2))
- c_V² = c1/c14
- c_S² = c2(2 − c14)/(c14(2 + 3c2))

These were scanned against four constraints:
- |α1| ≤ 10⁻⁴;
- |α2| ≤ 10⁻⁷;
- c_S², c_V² ≥ 1 (gravi-Cherenkov);
- |G_cos/G_N − 1| ≤ 1/8 (nucleosynthesis).

| Result | Value |
|---|---|
| largest allowed c14 | 2.4×10⁻⁵ (only in a thin band where c2 ≈ c14) |
| allowed c14, generically | up to about 2×10⁻⁷ |
| allowed c2 | up to 0.093 |

So the texture (the metric) must carry essentially all of gravity, at light speed to 10⁻¹⁵. The medium's own rest-frame flow can add at most about 10⁻⁷ (10⁻⁵ when tuned). This agrees with Oost, Mukohyama & Wang (2018). Gupta et al. (2021) tighten it further with binary pulsars; that was not re-derived here.

### P4. The drain law

- E55's one-parameter family (κ) consists of **different time slicings of the same Schwarzschild geometry**. In GR the slicing is a free choice, because lapse and shift are constraint fields. That is why no static observation could pick κ (E56).
- In a medium with a physical rest frame, the slicing is the medium's own, and the aether/khronon equation fixes it. **That equation is the drain law.** Its couplings are ≤ 10⁻⁵ to 10⁻⁷, so the drain follows the geometry rather than making it.
- *[cited from memory, not re-derived]* For static aether black holes, regularity at the spin-0 sound horizon picks one member of a one-parameter family (Eling & Jacobson 2006).

## Verdict

| Claim | Verdict |
|---|---|
| A fluid plus tensor texture gives exactly GR's two polarisations | **Yes, if** flow and clock rate are constraint fields (P1). |
| The flow obeys fluid (Euler/Bernoulli) dynamics | **No.** It is fixed by constraints (P1, E55, E58 P6). |
| One absolute clock (Galilean time everywhere) | **Ruled out**: unstable or ghost (P2). |
| One shared light cone | **Not explained.** It needs ξ = 1 (c13 = 0) to 10⁻¹⁵. In GR this follows from Lorentz/diffeomorphism symmetry; a Galilean substrate must explain it (agenda Q8). |
| The medium's own flow as a source of gravity | **At most about 10⁻⁷ of the effect** (P3). |

**In plain terms.** Space can be described exactly as a medium:
- the strain-like texture γ_ij is the substance that bends and carries waves;
- the flow and the clock rate tell objects how to move.

That description is GR rewritten, not a replacement for it. The fluid-like parts (flow and clock rate) are set by the texture and the matter at each instant. They have no independent fluid dynamics of their own. Any truly independent "substrate flow" is limited by experiment to a tiny correction.

## References

- Arnowitt, Deser & Misner (1959/1962).
- Hořava, PRD 79, 084008 (2009).
- Blas, Pujolàs & Sibiryakov, JHEP 10 (2009) 029; PRL 104, 181302 (2010).
- Jacobson & Mattingly, PRD 64, 024028 (2001); PRD 70, 024003 (2004).
- Foster (2006).
- Oost, Mukohyama & Wang, PRD 97, 124023 (2018), [arXiv:1802.04303](https://arxiv.org/abs/1802.04303).
- Gupta et al. (2021), [arXiv:2104.04596](https://arxiv.org/abs/2104.04596).
- Eling & Jacobson, CQG 23, 5625 (2006), cited from memory.
- Repo: E53, E54, E55, E56, E58.
