# Is space a medium? An honest status report on a "medium" picture of gravity and matter

**Author:** Shivam (ideas and direction). Calculations and drafting were done with Claude (Anthropic), an AI research assistant.
**Version / date:** v1.0, 16 December 2026. Not peer reviewed. Nothing here is a claimed discovery.
**Who this is for:** physicists who can spare 20 minutes to tell us where this is wrong, trivial, or already known.

## Abstract

We ask whether fluid dynamics and thermodynamics are one and the same as general relativity (GR), gravity and quantum behaviour, i.e. whether space is a medium. After about 50 numbered computational and analytical checks, our answer is: not as a literal claim. GR can be rewritten exactly in medium language (flow = shift, clock rate = lapse, texture = spatial metric), but this is the ADM form of GR and adds no content. Fluid and gravity are dual at horizons (as known from analogue gravity), not identical. We derive no Standard Model or cosmological number; every apparent match is priced as numerology and none survives. About 40 specific ideas are ruled out with stated reasons. Two substrate candidates remain: A (a substrate with a rest frame) and B (points random in spacetime, a causal set). A makes one sharp, cheap prediction, decided by the proton fraction of the highest-energy cosmic rays; B has no worked-out dynamics. A follow-up test of a collider-scale "hidden wall" lead found that it is not a prediction. We list what is typed in, what is dead, which numbers were checked against sources, and where we would most value expert help. Scripts and outputs are kept so every number can be re-run.

**Keywords:** analogue gravity, emergent gravity, thermodynamics of spacetime, causal sets, Lorentz violation, ultra-high-energy cosmic rays.

---

## 0. The short version

**The question.** Are fluid dynamics and thermodynamics "the same thing" as general relativity (GR), gravity and quantum behaviour at a fundamental level? Is space a medium, and is gravity what moving things feel from its motion?

**The honest answer after about 50 research steps (labelled E52 to E550):**

1. **As a literal claim ("space is an ordinary fluid and gravity is its flow"), the answer is no.** Every precise version of that claim we tested failed (section 5). What survives is a *translation*: GR can be written exactly in medium words (a flow, a clock rate, a texture). That translation is the ADM (3+1) form of GR read in fluid language. It explains nothing GR does not, and we do not present it as new physics. Its value is as a bookkeeping device that tells us which extra ingredients any real "substrate" would need.
2. **Thermodynamics and gravity do connect, but through horizons, as Jacobson (1995) and others showed.** We reproduced the relevant checks on discrete substrates. We found no new thermodynamic result.
3. **We did not derive any number of the Standard Model or cosmology.** Not the lepton masses, not the force strengths, not the dark-energy size beyond a coincidence of order one, not a0. Where a number matched, we priced it as numerology (section 6) and, in each case, the match was within what chance gives or was an input in disguise.
4. **We narrowed the space of options.** About 40 specific ideas are ruled out with a stated reason (section 5). Two substrate candidates survive, each with an unpaid cost (section 4).
5. **There is exactly one test that is cheap, sharp and decided by existing instruments**: the proton fraction of the highest-energy cosmic rays decides one of the two candidates (A) by the end of AugerPrime running. A collider-scale "wall scale" lead that we first floated was tested further (E560) and is **not** a prediction: it is dropped from the list of tests (section 6, note after item 3).

If you read only one section, read section 3 (what is typed in) and section 5 (what is dead).

---

## 1. What the theory is, in plain words

**The medium picture of gravity (a translation, not a theory).** Take GR in ADM form: a spatial metric, a lapse (clock rate) and a shift (a flow). Read these as:
- **flow** = the shift vector, how space "streams" past observers;
- **clock rate** = the lapse, the local wave speed of the medium;
- **texture** = the spatial metric, the strain-like part that carries gravitational waves.

This is exact for any GR solution (checked on Schwarzschild, Kerr, Painlevé-Gullstrand-type flows, horizons, light bending, frame dragging; section 4 of our long document has the scorecard). Because it is just GR, agreement with measurement is consistency, not evidence for a medium. We state this clearly because earlier drafts did not.

**What is genuinely informative in the translation** (all inside the ansatz stated, see caveats):
- The flow and the clock rate are *constraint* fields (fixed instant by instant by the texture and matter). Only the texture has its own dynamics, and its waves are gravitational waves. A conserved density-and-flow fluid with ordinary fluid equations cannot reproduce a mass's gravity (E55) or gravitational waves (E56), proved within the steady, barotropic, irrotational, spherical ansatz used. Outside that ansatz these are not theorems.
- Gravity-as-flow requires one number (lambda) to be exactly 1, which is the same statement as "gravity travels at the light speed".
- E = mc^2 for trapped waves requires that all the medium's waves share one light cone.
- Experiment allows any additional, genuinely fluid-like flow to contribute at most about 1e-7 of gravity (E60).

**Thermodynamics.** Einstein's equation follows from the Clausius relation on local horizons if the substrate looks the same in all directions (Jacobson). On discrete substrates we found: a cubic crystal fails the isotropy requirement by 27 percent (E52); a random, evenly spread (hyperuniform) substrate passes at the 0.5 percent level in 2D/3D and passes photon-scattering bounds when couplings follow each cell's own geometry (E57, E59); Verlinde's "entropic force" step is exactly the slope of Jacobson's first law, not an independent mechanism (E90). The Unruh-temperature half also works (E90). This is a consistency check of known physics on a discrete substrate, not a new result.

**Where the analogy to real fluids holds and where it does not (the original question).** E410-E412: fluid and gravity are *exactly* dual at horizons (the analogue-gravity literature: Unruh, Volovik, Visser) but this is a duality in the wave sector, not an identity of the underlying dynamics. A medium reproducing all of GR must be strongly coupled and cannot be a weakly interacting classical fluid.

---

## 2. What is derived (and under which assumptions)

Labels: **[exact]** algebra we checked; **[computed]** our numerics, mostly toy models; **[established]** published physics we used.

| Result | Status | Assumption / caveat |
|---|---|---|
| GR in flow / clock / texture form | [exact] | It is GR. No new content. |
| Flow and clock rate are constraints, only texture propagates | [exact] | Inside GR's ADM structure. |
| No conserved-fluid or density-plus-flow origin of gravity | [exact] | Steady, barotropic, irrotational, spherical ansatz (E55); a heuristic version elsewhere (pion beats it). |
| One light cone is needed for E = mc^2 of trapped waves | [computed] | Soliton solver, 1.1 percent in slope (E61). |
| Mass as trapped energy held by a vacuum-like pressure: M = 4BV, weight = inertia | [exact] for any bag | **This is the MIT bag model**, with fitted bag constant. "B" is three unrelated scales across papers. It is real for nucleons (99.9 percent of everyday mass) only as the established QCD bag picture, not as a derived medium result (E190-E193). |
| Pressure that traps must be vacuum-like (rho + P = 0), not a fluid at rest | [computed] | A fluid at rest breaks weight = inertia by at least 50 percent, the equivalence principle by about 12 orders (E192). |
| rho + P = 0 follows if each created grain carries fixed energy and volume | [exact] | The creation rule is an input, not derived (E500). A medium at rest has P near 0. |
| Spin-1/2 from defects (4 pi sign, hedgehog plus doublet, string-net) | [computed] | Works, but the fermionic sector is chosen; none gives a light electron (E420-E422). |
| One light cone for photon plus fermion on a random 3D mesh | [computed] | Ratio 0.983 on the sizes run, still closing (E490-E497). |
| A protected chiral zero mode gives mass = M0 exp(-M0 d), beating the "Compton wall" | [computed] | 1D toy; needs a layered hidden direction with rigid size; predicts no number (E290-E295). |
| A left-handed mode is robust; mirror partner always exists | [computed] | Edge/wall index in 2D/1D toys (E520). |
| Flux channel gives Coulomb's law with like charges repelling, on lattice and random graph | [computed] | Strength alpha = two free numbers (E330-E337). |
| Gravity's weakness = (m_p/M_Pl)^2 = 1/alpha_G about 53 at the grain | [computed] | A reformulation; not derived. |
| Dark-energy size: Lambda * sqrt(V) = 0.72 | [computed] | Equals the age of the universe squared, i.e. the coincidence problem restated. Not a precision success (E300-E306, correcting E255). |

---

## 3. What is typed in (inputs, not predictions)

This is the section a referee will care about most.

- **Every Standard Model parameter.** Lepton and quark masses, mixing, the three gauge couplings, theta, the Higgs scale. The medium predicts none of them.
- **The integer 3** (colours, generations, the Z3 lock behind one-third charges, winding 6). Anomaly cancellation gives 1/N_c once the hypercharge pattern is set, but N_c = 1, 3, 5 all pass (E520).
- **Koide's relation** (u^2 = 2 to 1.5e-5). Ten equivalent faces of it were searched for a principle; none was found. Our best structure ("mass = square of a Z3 circulant") is a re-statement, worth about 16 bits of tuning.
- **Dark energy.** A constant Lambda, or a constant plus a small ripple (alpha at most 0.01). Neither candidate substrate generates its dynamics from its own rules (E250-E255).
- **a0 = c H0 / 2 pi** (a MOND-like scale). Fits within 0.13 dex but the 1/(2 pi) is not derived by any horizon rule we tried, and rho(a0)/rho(Lambda) is the same statement, not an independent coincidence (E400, E530, E550).
- **Newton's G** in terms of the grain: not derived. Three routes give a grain size of 0.6 to 6 Planck lengths (E450-E453).
- **Left-handed weak force.** Needs an orientation input; a causal set cannot supply left-vs-right (E520).
- **Which grains are created and with what energy** (P = -rho), i.e. the medium's equation of state.

**Numerology rule we adopted (E336).** Price any proposed closed-form match as minus log2(chance). Look above 10 bits, claim only above 25. Applied: a table of constants matched to 4-5 digits occurs about 1500 times per target by chance; ln(M_Pl/m_e) = 51.5 vs 1/alpha_grain = 53.0 is a 32 percent chance coincidence (killed, E550); 1/(pi alpha) = 43.62 vs ln(M_Pl/m_p) = 44.01 is about 3 bits (no mechanism).

---

## 4. Two surviving candidates, A and B, and what each costs

An important framing correction from our own referee audit (E340): **A and B are not two complete, coherent pictures.** Evidence in favour of each is split by *sector*. Flow, the quantum Born-rule toy, and thermodynamic isotropy tests are A-type. One light cone for matter, vacuum-like pressure, and relational time are B-type. We keep the labels because the sharpest tests are different for each.

**A: a spatial substrate with a rest frame.**
- Costs: (i) every species' speed must be tuned equal to about 1 part in 1e23 if matter is made of substrate waves (E80); a loop-level leak from the rest frame adds 1e-4 to 1e-2 unless bare constants are tuned to 1e-16 to 1e-22 (E160); (ii) a third price from chemistry data: a spin-frame coupling below 2.4e-25 (E310-E319); (iii) the rest-frame flow coupling c2 must be below about 0.004 from structure growth (E324); (iv) pressure at rest is about 0, not -rho (E500).
- Prediction: the grain makes light slower at high energy (E140-E141: eta = -0.67 at 3.15 Planck lengths, 45 times Auger's number), so the universe would be transparent to ultra-high-energy photons above about 1e18 eV. **This is an on/off test**, decided by the proton fraction at 10^19.5 to 10^20 eV.
- Current standing (E360): not killed. Auger's reference composition fit gives about 0 percent protons above 1e19 eV, which gives no bound; A dies only in Auger's proton-rich alternative (about 31 percent). Our rough, subjective odds that A is already excluded are about 0.1 percent if protons are 0.1 to 1 percent of the flux, 25 percent if 0 to 10 percent, and 76 percent if 10 to 31 percent (priors of ours, not data).
- What decides it: AugerPrime muon-resolved proton fraction above 10^19.5 eV. Roughly: at or above 5 to 10 percent protons together with a photon limit improved by 2 to 3 kills A; below 2 percent leaves A alive. A full cosmic-ray propagation run with Lorentz violation (CRPropa or EleCa) has **not** been done; our estimate is a toy flux calculation.

**B: points random in spacetime (a causal set).**
- Benefits: no preferred frame (probability 0.61 that nothing is singled out), so one light cone comes by symmetry; relational time and rho + P = 0 fit naturally.
- Costs: (i) **B has no worked-out dynamics.** The known entropy problem for random causal sets (Kleitman-Rothschild layers) is not cured in our work; the repository's own audit says the cure is not established. This is the most serious weakness of B and we state it first. (ii) Wave propagation: the naive local operator heats waves; a retarded-propagator formulation gives a wide acceptable window for the nonlocality length (1e-28 to 2e-19 m), but that was shown only for a 1+1 D measurement and a sourced 3+1 D scalar. Interacting, spin-1/2 and spin-1 fields in this formulation are untested. (iii) The "swerve" (random momentum kicks) bound is a dimensional estimate that overshoots by about 118 orders, not yet redone. (iv) Dark energy: the simple everpresent-Lambda model fails (supernova + DESI shape Delta chi^2 about 1000, none of 6e7 histories within 9). Only constant plus ripple passes, so Lambda is an input as in A. (v) The causal order is mirror-blind, so chirality needs an extra input (E520).
- Predictions: none that is sharp and cheap. Dark-energy wandering (the old prediction) no longer separates A from B (E255).

**What does not separate A from B** (each checked): gravitational-wave memory (grain corrections 1e-82 vs 7e-43 at 10 Hz, E204), relational time (E235), strings (E248), the six known puzzles (E320-E326), spin-1/2 defects (E421), vacuum equation of state (E500), chirality (E520), force strengths (E330-E337), a0 (E530), superradiance lab tests (E380).

---

## 5. What is ruled out (about 40 ideas, with reasons)

An audit of 38 earlier kills (E270-E275) reversed none. Selected, grouped:

**Fluid-as-gravity.** Conserved fluid whose flow is gravity (E55); density-plus-flow only (E56); delayed pull from a source's old position (naive version first-order anti-damping, 3e5 too large; a retarded field is fine, E53, E275); masses sliding through an undragged medium (E58); elastic or solid space (shear modulus below 1e10 Pa, E150); classical local fluid as the origin of quantum behaviour (E110); a medium with ordinary friction that settles like a pond (GW170817 bounds viscosity, E211); gravity as resonance between bodies' pulsations (fails sign, range, and energy bill, E211).

**Substrate geometry.** Cubic crystal (E52, E57); rest-frame clocks ticking together (E60); a rest-frame substrate where matter is also made of substrate waves, unless tuned to 1e-23 (E80, E160). (An earlier kill of a Poisson substrate, E57, was withdrawn: couplings that follow cell geometry pass, E59.)

**Cosmic history.** The CMB as the product of later events or restless medium (8 times short in energy, E210); late events moving galaxies (at most 45 km/s, E210); redshift from random motion or tired light (E210); texture-wave radiation as the Hubble-tension solution (closes 27 to 34 percent, sits 2 sigma above measured N_eff, E322).

**Mass and leptons.** Mass as trapped kinetic energy for the electron, muon and tau (size 1e3 to 1e7 too big; the same "Compton wall" kills knots, string loops and point-defect clouds, E191, E220, E245, E267, E271); lepton masses from knot energy or winding integers (no better than random triples, E220-E222); the electron as a point defect with a stressed-grain cloud (weighs 1e23 electron masses, E267); vibration levels as generations (a dense ladder, E267); a symmetric ring of folds for charged leptons (E172-E173; not ruled out for neutrinos, a prediction in section 7); tunnelling exponents for 207 and 3477 (as good as 80 percent of random triples, E269); radiative and Froggatt-Nielsen ladders (accommodate 27 to 98 percent of random triples, E266); a symmetry or "equipartition" that forces Koide (E263); Koide as a law of other triples (neutrinos at most Q = 0.585, quarks 0.89 and 0.74, E264); a species-dependent coupling of lepton mass to clock or texture (below 2e-10, E262); electron mass tracking a dynamical dark energy (needs |1+w| below 1e-6, E314).

**Strings.** A wave-only line (unstable at the exact rate 0.26, E246); a plain Galilean superfluid vortex as a Nambu-Goto string (infinite tension, no light cone, E240, E242); string-theory graviton and extra dimensions from a medium string (E244); a Planck-tension string network today (Gmu would be 6 against a limit of 1e-7, E247). Strings do fit hadron flux tubes (Regge slope within 5 to 16 percent of lattice QCD, E243), which is established QCD physics.

**Dark energy.** The simplest everpresent Lambda (E182, E250-E255); second-scale variants and holographic or Ricci rules keeping the size and fixing the timing (E253, E300-E306); a self-tuning vacuum as the *source* of dark energy (averages to dust, 10 sigma, E200).

**Forces and couplings.** A flow-source channel as electromagnetism (attracts like with like, E202); induced (Sakharov) gauge couplings (no common cutoff, E332); closed-form "derivations" of alpha or sin^2 theta_W (numerology, E336).

**Particle puzzles.** Gravity-strength exchange as the cause of the proton-radius, muon g-2 or neutron-lifetime anomalies (1e27 to 1e36 too weak, E320, E321, E325); any medium expansion-rate lever as a cure for the lithium problem (best removes 2.6 of the 66 percent needed, E323).

**Other.** Black-hole bounce to a persisting white hole (the inner horizon is unstable by a factor e per 3e-57 s for one solar mass, E62, E64, E66); several "dark matter as medium" variants collapse to ordinary CDM or add a new scale (E390-E392); a 4D growth rule from simple chain, layered, or drifting growth (E491, E470); the idea that the Cs-Rb alpha tension has a medium explanation (it does not, E319).

---

## 6. Tests and what they would tell us

Ordered by how sharp and how reachable.

1. **Ultra-high-energy photons and the proton fraction (decides A).** Quantity: proton fraction at 10^19.5 to 10^20 eV, plus the photon-fraction limit (now 1.6 / 1.2 / 3.2 percent above 10 / 20 / 40 EeV, last updated 2022). Instrument: AugerPrime, later GRAND. Outcome: at least 5 to 10 percent protons with a photon limit tighter by 2 to 3 excludes A as built; under 2 percent leaves A alive. Phase II exposure roughly doubles by 2035, so this may stay open for a decade. Caveat: the exclusion threshold comes from our toy flux estimate. We have not run a propagation code with Lorentz violation.
2. **Neutrino mass sum, if neutrinos sit on an even ring (E272).** Prediction: sum at least 0.077 eV (normal ordering), 0.115 eV (alternative law), or about 0.099 eV (inverted ordering with lightest above 3 micro-eV). DESI DR2 + CMB limit: 0.064 eV in LCDM, 0.16 eV with evolving dark energy. So the ring idea is disfavoured unless dark energy evolves; JUNO's ordering and a cosmological bound below 0.077 eV would end it. It predicts no mixing.
3. **Family bosons if Koide holds at the pole through a Sumino-type sector (E273, E284-E285).** Heavy flavour gauge bosons, lightest about 3.4 TeV with effective contact scale 28 TeV; crude mu to 3e limits push the sector above 55 to 90 TeV now. One-loop condition alpha_F = 4 alpha(m_tau). **Update:** the mu to e gamma limit we first typed in (4.2e-13, MEG 2016) is superseded by MEG II, B < 1.5e-13 at 90% CL [R20]. If that bound drove the 55 to 90 TeV figure and the amplitude is dimension 6, the scale rises by (4.2/1.5)^(1/4), about 1.3. This scaling is our estimate; the flavour bounds have not been re-run.
4. **Rest-frame flow coupling and structure growth (A, E324).** c2 below about 0.004. A CAMB/Boltzmann fit with G_cos free would bound this to 1 to 2 percent; not done.
5. **Cosmic-string network (E247).** Only if one is found; CMB gives G mu below about 1e-7, pulsar timing fits 1e-11.9 to 1e-9.9 without being a detection. Reconnection probability would separate field-theory (near 1) from string-theory strings (1e-3 to 1). Does not separate A from B.
6. **Gravitational-wave memory (E204).** A step at the GR size passes any medium without a restoring term; a missing step at low frequency would signal a mass-like term already bounded by E150. About 166 LVK events was our optimistic estimate; hierarchical-analysis forecasts say about 2000 for 1 sigma.
7. **Non-equilibrium quantum signalling (E203).** Only if relic non-equilibrium can be found; no way known.
8. **Wide binaries and a0 evolution.** Not tests of our theory (a0 is typed in) but they constrain any model using a0 = c H0 / 2 pi: a0 evolving with H(z) is disfavoured by Genzel discs at z about 2 (E400); wide-binary results are contested (about 2.5 sigma for Newton in two 2026 analyses, versus earlier MOND-like claims).

**Dropped from the test list: the "wall scale".** An earlier draft listed a collider-scale lead (a wall scale of 0.1 to 2.5 TeV, from a left-handed-only weak coupling tied to the light electron). The follow-up on a random 3D medium with hidden layers (E560) found: the light zero mode and the chirality work cleanly, but the prefactor K is not universal (it behaves as exp(2 kappa w)); disorder sets a leak floor of about 0.4 jitter^2; the matter and substrate light cones are not automatically equal (ratio c_f/c_s 0.33 to 0.69); and the resulting lower bound on the scale ranges from 30 GeV to 3 TeV depending on assumptions. There is no testable prediction, so it is removed from the list above and kept as an open problem (section 7, item 4).

---

## 7. Open problems, in order of how much we would value outside help

1. **Does B have dynamics?** Kleitman-Rothschild dominance of random causal sets; whether a sequential-growth or other rule gives a manifold-like causal set with a Lorentz-invariant ensemble. Without this, B is a label.
2. **Why 3+1 D?** No simple growth rule gave 4D (E491, E470); the 4D Benincasa-Dowker action does not select 4D; no stable 4D phase to N = 96.
3. **Electron lightness and the Koide relation.** Is there any principle for u^2 = 2 (to 1.5e-5) that is not a re-statement? Our search (E280-E288) found none.
4. **A left-only force without a fourth dimension, and the hidden wall.** The hidden-wall construction works for the light mode and chirality but gives no universal number (E560). Weyl nodes in a He-3A-like medium with a gauge field coupled through one node is the untested route (E520).
5. **Dark energy dynamics** that fit both early and late data from the medium's own rules (E250-E255, E300-E306 say none does).
6. **Quantum side.** Born rule only in a two-particle toy; spin, statistics, relativistic version (needs a preferred foliation: Duerr et al. arXiv:1307.1714 is an untested pointer).
7. **a0 and dark matter.** Why c H0 / 2 pi? No horizon rule gives 2 pi; clusters stay short by 1.3 to 2.
8. **Black-hole information.** Medium memory 1e75 bits is too small; B's area law is unconfirmed (E470-E474).
9. **Unchecked bounds** flagged in the notes: swerve limit on a real sprinkling; Unruh/area-law isotropy on a 3+1 D causal set; the m-exponent of E180's wave law (a fitted m^3 law extrapolated 21 orders in mass, where m^2 would give 1e15 for the electron).

---

## 8. Caveats a reader should hold in mind

- **Most numerics are low-dimensional toys** (1D or 2D walls and chains, 2D causal sets, a scalar field), with the physical statement extrapolated. Where a conclusion rests on this, the text says "toy".
- **Several inputs were typed from memory** (for example crude flavour bounds, some limits of SME-type coefficients). A referee audit rechecked about 30 quoted numbers against sources and found none wrong in arithmetic, and one outdated limit (mu to e gamma, now updated). For this version we re-checked three headline limits against the arXiv papers: MEG II B < 1.5e-13 [R20], the Auger photon-fraction limits 1.6 / 1.2 / 3.2 percent above 10 / 20 / 40 EeV at 95% CL [R18], and the DESI DR2 + CMB neutrino sum, 0.064 eV in LCDM and 0.16 eV for w0wa [R19]. All three match what the text says. Other typed limits remain unchecked. The weak links are framing and scope, not arithmetic.
- **Rerun status.** Of 80 scripts re-run in a scratch environment: 46 identical, 9 differ by roundoff or Monte Carlo, 21 did not finish in 150 to 900 s (these include B's wave tests and several dark-energy runs; no physics number changed on those that did run), 4 failed to start because of missing data or packages. A two-hour overnight rerun of the unfinished ones is still pending.
- **About nine corrections in two days** of fast iteration: claims have been revised, including E57's Poisson kill (withdrawn), E80's "most probable" (retracted by E81), E255's one success (shrunk by E300-E306), and the repository's family-boson coupling 1.5 alpha (wrong, 4 alpha). We list this so that readers weight the numbers accordingly.
- **"Firm" in earlier documents** meant "consistent with all checks so far"; items like the bag mass are established QCD, not derived here.
- **AI involvement.** Calculations and drafting were done by an AI assistant under the author's direction. The scripts and outputs are kept so that any number can be re-run.

---

## 9. What we would like from you

1. Is the "GR in medium words" statement already standard, and under which name (ADM, Painleve-Gullstrand, analogue gravity, Volovik's tetrad picture)? Is there anything beyond the known analogue-gravity literature in sections 1 and 2?
2. Is the Auger-based test of A (section 6, item 1) correctly framed? In particular, would you trust a transparency argument based on a pair-production threshold shift with a Lorentz-violating dispersion of the size given, and which propagation code and photon-flux assumptions would you require?
3. Is there a known result on dynamics for random causal sets that settles item 1 of section 7?
4. Is our treatment of the hidden-wall construction (section 6, note after item 3) correct that it gives no universal number, or is there a cleaner set-up where it does?
5. Anything we claimed as "ruled out" that is not, or "typed in" that is in fact derivable?

---

## Where to find the details

Materials (scripts, outputs, long documents) are available on request and will be deposited with the archived version of this note.

- Long consolidated document with scorecard, equations and change log: `research/THEORY_CURRENT.md` (about 190 KB).
- Per-result notes and scripts: folders E400 to E550 (and `research/` for E52 to E375), each with a script and its printed output.
- Referee audit of the whole theory: `research/E340_referee_audit_of_the_whole_theory.md`.

---

## References

[R1] T. Jacobson, Thermodynamics of spacetime: the Einstein equation of state, Phys. Rev. Lett. 75, 1260 (1995), arXiv:gr-qc/9504004.
[R2] W. G. Unruh, Experimental black-hole evaporation?, Phys. Rev. Lett. 46, 1351 (1981).
[R3] C. Barcelo, S. Liberati, M. Visser, Analogue gravity, Living Rev. Relativ. 14, 3 (2011), arXiv:gr-qc/0505065.
[R4] G. E. Volovik, The Universe in a Helium Droplet, Oxford University Press (2003).
[R5] E. Verlinde, On the origin of gravity and the laws of Newton, JHEP 04, 029 (2011), arXiv:1001.0785.
[R6] R. Arnowitt, S. Deser, C. W. Misner, The dynamics of general relativity, Gen. Relativ. Gravit. 40, 1997 (2008), arXiv:gr-qc/0405109.
[R7] A. J. S. Hamilton, J. P. Lisle, The river model of black holes, Am. J. Phys. 76, 519 (2008), arXiv:gr-qc/0411060.
[R8] A. Chodos, R. L. Jaffe, K. Johnson, C. B. Thorn, V. F. Weisskopf, New extended model of hadrons, Phys. Rev. D 9, 3471 (1974).
[R9] Y. Koide, A new view of quark and lepton mass hierarchy, Phys. Rev. D 28, 252 (1983).
[R10] Y. Sumino, Family gauge symmetry as an origin of Koide's mass formula and charged lepton spectrum, Phys. Lett. B 671, 477 (2009), arXiv:0812.2103.
[R11] L. Bombelli, J. Lee, D. Meyer, R. D. Sorkin, Space-time as a causal set, Phys. Rev. Lett. 59, 521 (1987).
[R12] D. Kleitman, B. Rothschild, Asymptotic enumeration of partial orders on a finite set, Trans. Am. Math. Soc. 205, 205 (1975).
[R13] D. P. Rideout, R. D. Sorkin, A classical sequential growth dynamics for causal sets, Phys. Rev. D 61, 024002 (2000), arXiv:gr-qc/9904062.
[R14] D. Benincasa, F. Dowker, The scalar curvature of a causal set, Phys. Rev. Lett. 104, 181301 (2010), arXiv:1001.2725.
[R15] M. Ahmed, S. Dodelson, P. B. Greene, R. Sorkin, Everpresent Lambda, Phys. Rev. D 69, 103523 (2004), arXiv:astro-ph/0209274.
[R16] G. Galaverni, G. Sigl, Lorentz violation for photons and ultra-high energy cosmic rays, Phys. Rev. Lett. 100, 021102 (2008), arXiv:0708.1737.
[R17] Pierre Auger Collaboration, Testing effects of Lorentz invariance violation in the propagation of astroparticles with the Pierre Auger Observatory, arXiv:2112.06773.
[R18] Pierre Auger Collaboration, Search for photons above 10^19 eV with the surface detector of the Pierre Auger Observatory, arXiv:2209.05926.
[R19] DESI Collaboration, DESI DR2 results II: measurements of baryon acoustic oscillations and cosmological constraints, arXiv:2503.14738.
[R20] MEG II Collaboration, New limit on the mu+ -> e+ gamma decay with the MEG II experiment, arXiv:2504.15711.
[R21] D. Duerr, S. Goldstein, T. Norsen, W. Struyve, N. Zanghi, Can Bohmian mechanics be made relativistic?, Proc. R. Soc. A 470, 20130699 (2014), arXiv:1307.1714.
[R22] LIGO/Virgo and Fermi-GBM, GW170817: observation of gravitational waves from a binary neutron star inspiral, Phys. Rev. Lett. 119, 161101 (2017).
[R23] S. McGaugh, F. Lelli, J. Schombert, Radial acceleration relation in rotationally supported galaxies, Phys. Rev. Lett. 117, 201101 (2016), arXiv:1609.05917.
[R24] A. D. Sakharov, Vacuum quantum fluctuations in curved space and the theory of gravitation, Dokl. Akad. Nauk SSSR 177, 70 (1967).

Where each reference is used: Jacobson [R1]; analogue gravity [R2-R4]; Verlinde [R5]; ADM and Painleve-Gullstrand [R6, R7]; bag model [R8]; Koide and Sumino [R9, R10]; causal sets [R11-R15]; Lorentz-violation test [R16, R17]; limits re-checked [R18-R20]; relativistic quantum pointer [R21]; GW170817 viscosity bound [R22]; a0 [R23]; induced gauge couplings [R24]. References R1-R17 and R21-R24 are cited from memory by the drafting assistant and were not re-fetched in this version except where marked in section 8; check them before submission.
