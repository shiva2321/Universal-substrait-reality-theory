<a id="e280"></a>
## E280 — Koide's relation has ten exact faces, and they all say "two things weigh the same" (2026-12-14)

*Standalone entry; block E280–E289 / r285–r294. Thread "Find the principle behind Koide's pattern". Builds on E260 (circulant form), E263 (symmetry axes) and E268 (strain triple).*

**Question.** Koide's relation is u² = 2 for the circulant s_k = a(1 + u cos(δ + 2πk/3)) (s_k = √m_k). It can be written in many ways. Which way points at a physical principle?

**Method (r285).** Write each candidate statement as an expression that should vanish, and let sympy check that it is exactly proportional to (u² − 2) and does not depend on δ.

**Results (computed here; sympy proofs, all independent of δ).**
- Ten statements are the same equation: Q = 2/3; the amplitude u² = 2; equal power in the singlet and the doublet Fourier modes; the root vector is 45° from (1,1,1); it is a null vector in R^{1,2}; e₂ = e₁²/6; Σ s² = 4 Σ_{i<j} s_i s_j; the sum of squared gaps equals (Σ s)²; the spread of the roots equals their mean (CV = 1); Σ m = 4 Σ √(m_i m_j). Two more: volume energy = shape energy at Poisson ratio 0, and a DeWitt-type kinetic form with λ_K = 2/3 (GR has λ_K = 1).
- Position-space face: the first row of the circulant has weights (1/2, 1/4, 1/4): "stay here" 1/2, "move left or right" 1/4 each. That is a 50:50 superposition of "here" and "not here".
- Real leptons: u² = 1.999987 (miss 1.3×10⁻⁵, 0.43σ). Every face holds to the same 1.5×10⁻⁵ (singlet/doublet power 1.0000066; angle 44.99991°; CV 0.9999967). With u² = 2 exactly, (m_e, m_μ) give δ = 0.222222047 against 2/9 (miss 8×10⁻⁷).
- Per-mode equipartition would give weight 1:2 (singlet : doublet), i.e. u² = 4, Q = 1, one heavy lepton. Koide needs 1:1: the doublet counts half per mode.
- None of the faces says anything about δ.

**Plain English.**
- Koide's rule is not ten facts. It is one fact written ten ways, so having ten nice faces is no extra evidence.
- Every face says the same thing in different words: the part of the three masses that is "common" weighs exactly as much as the part that is "different". Ordinary sharing (equipartition) would weigh the "different" part twice as much.
- So a principle has to explain a 1:1 split between one mode and two modes. That is the target for the rest of this thread.

**Status:** algebra **proved (sympy)**; lepton numbers **computed here** from the E260 inputs.

**Files:** [`r285_ten_faces_of_u2_equals_2.py`](r285_ten_faces_of_u2_equals_2.py) (8 s), results [r285](results/r285_ten_faces_of_u2_equals_2.txt), figure ![E280](figures/r285_ten_faces_of_u2_equals_2_overview.png)
