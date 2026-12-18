<a id="e268"></a>
## E268 — Three leptons as the three principal modes of a strain matrix: the circulant form is automatic, the 45° lock is not (2026-12-14)

*Standalone entry (reasoning plus r273); block E260–E269 / r265–r274 (full after this round). Thread "Find a route to lepton masses".*

**Question (Shivam).** A static strain or twist in a 3-D medium is a symmetric 3×3 matrix with three principal values. Does that give three families, and does the coupling across the three axes naturally lock the vector (√m_e, √m_μ, √m_τ) at 45° from (1,1,1), which is Koide's relation?

**What was computed (r273).**

**A. The circulant form is an identity for any strain matrix.** The three principal values of any real symmetric 3×3 matrix S can be written s_k = s̄ [1 + u cos(φ + 2πk/3)], with u² = 6|dev S|²/(tr S)² and φ the Lode angle of solid mechanics (checked on 20 000 random matrices to 4×10⁻¹⁴). So the Brannen form of E260 needs **no Z₃ symmetry** when the masses are squares of principal values. Koide (u² = 2) is then exactly **|dev S|² = (tr S)²/3**: the shape part and the volume part of the strain have equal weight, i.e. 45°.
- Measured leptons: Q = 0.6666645 ± 5.1×10⁻⁶, angle 44.9999° ± 0.0002°; u² = 1.999987; Lode angle 12.7° of the 0 to 60° range (the two ends are the "two equal values" cases).
- The point of E260 stands: Koide is a single number, and here it means volume and shape carry equal weight.

**B. An isotropic medium's energy cannot give three distinct values until degree 6.** For rotation-invariant energies the Lode angle enters only through r = tr(dev S)³, and r appears *linearly* in every term up to degree 5. A function linear in cos 3φ is minimised at the boundary, which means **two equal principal values, so two equal masses**. Three distinct values need the degree-6 term r².
- Scan of 3000 random energies of degree ≤ 4: 29 % hydrostatic (three equal values), 71 % axisymmetric (two equal), **0.0 % with three distinct values**.
- 30 000 energies of degree ≤ 6: 5.1 % give three distinct values. Among those, Q lies within 0.01 of 2/3 for 1.0 %; a ±5×10⁻⁶ window is about 5×10⁻⁶ of the cases (5×10⁻⁵ given a lepton-like hierarchy). The Lode angle and u² are set by coupling ratios, so **there is no preferred 45°**.

**C. Other candidate locks.**
- *Equal bulk and shear energy.* With W = (K/2)(tr ε)² + μ|dev ε|², the Koide split gives W_bulk/W_shear = 3K/2μ. Equal energies mean K = 2μ/3, Poisson ratio ν = 0 (cork-like). That is a statement about the medium's material constants plus a second assumption that the triple sits at that split; ν = 0 is not special for gravity's medium.
- *Plane stress (two stresses, the third zero), closed form.* Three masses from (scale, stress ratio, Poisson ratio) are always solvable; the 16 solutions have ν between −0.33 and +0.20, none at a nice fraction (the nearest, 0.1988 against 1/5, is 10× the precision of ~10⁻⁴).
- *Two equal sources at an angle.* Eigenvalues 0 and A(1 ± cos θ) give Q = (1 + cos²θ)/2, which is 2/3 at the magic angle cos θ = 1/√3 (cube axis against body diagonal) and gives m_μ/m_τ = (2 − √3)² = 0.072 with m_e = 0. Adding an isotropic offset to give the electron its mass pushes Q to 0.641 and the muon root ratio to 0.280 (data 0.244). This is the electron-massless limit of E260, not the leptons.

**D. Random-matrix census.** Of 4 million random symmetric matrices (masses = squares of the eigenvalues): 2.6 % have a lepton-like hierarchy (smallest/largest 0.005 to 0.05, middle/largest 0.15 to 0.35), 4.6 % have an electron-like small root, and Q within ±5×10⁻⁶ of 2/3 holds for 3.7×10⁻⁶ of them (6×10⁻⁵ given the hierarchy). A strain triple makes lepton-like hierarchies cheaply; the 45° is the expensive part.

**In plain English.**
- Three principal strains do give three numbers, and they automatically have the "Koide-type" shape (the Lode angle plays the role of the phase). That is useful: the circulant structure of E260 and E265 needs no special Z₃ ring.
- But **nothing locks the angle at 45°**. The equal-weight condition is a single relation on the medium that has to be supplied, worth about 5×10⁻⁶ to 5×10⁻⁵ (14 to 17 bits).
- A medium whose energy is a smooth function of strain gives, up to degree 5, only one or two *distinct* masses. Three different leptons need a sixth-order term, and then their ratios are free.

**What would change this verdict.** A principle that makes the shape and volume parts of the lepton strain equally weighted, for example an exchange (duality) symmetry between them, or an elastic relation with ν = 0 that also fixes where the triple sits. That is the same target as E266's first step (u² = 2), now in strain language.

**Caveats.** Masses are taken as squares of principal values (a choice). Energies are polynomial with random couplings in [−1, 1] (an arbitrary prior); the Gaussian matrix prior is also a choice. The plane-stress niceness check uses fractions with denominator ≤ 8.

**Status:** computed (r273) and exact (identity, linearity argument). Verdict: **Brannen form = Lode angle, free; 45° not locked; Koide stays an input.**

**References:** E260, E263, E265, E266; Lode (1926) for the angle; Brannen (2006); Koide (1982).

**Files:** [`r273_strain_matrix_and_the_45_degree_lock.py`](r273_strain_matrix_and_the_45_degree_lock.py) (30 s), results [r273](results/r273_strain_matrix_and_the_45_degree_lock.txt), figure ![E268](figures/r273_strain_matrix_and_the_45_degree_lock_lode_angle_and_Q.png).
