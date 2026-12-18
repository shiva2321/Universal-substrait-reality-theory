# Research agenda, version 1 (draft for Shivam to confirm)

*Written 2026-12-13. Nothing in this file has been run yet. It is a plan, to be agreed before any work starts. It is a new file; no existing file was changed.*

**Labels used below**
- **[known]** published physics or a result already computed in this repo (with the entry named).
- **[guess]** my own judgement, not yet checked. Please challenge these.
- **[to check]** a number quoted from memory that must be looked up before it is used as a test.

---

## 1. The one big question

> Are fluid dynamics and thermodynamics the *same thing* as gravity (general relativity) and quantum behaviour, seen at a different level? Concretely: is space a medium (a superfluid "substrate") whose flow, heat and waves *are* gravity, time and particles?

To answer "yes" we need more than analogies. We need one medium, with one set of rules, that produces the measured numbers of gravity and quantum physics without being told them. To answer "no" we need a clean failure: a measured fact that no such medium can reproduce.

## 2. Where we stand (the scorecard so far)

**What maps across exactly [known]:**

| Fluid / heat idea | Gravity / quantum idea | Status |
|---|---|---|
| A flow falling inward at escape speed (the "river") | Schwarzschild black hole, outside matter | Exact. Mercury's orbit comes out right (E53). |
| Sound in a moving fluid feels an effective curved space-time | Light in curved space-time | Exact for one kind of wave (Unruh 1981, Visser 1998). |
| Heat and entropy across a boundary | Horizon temperature, entropy ∝ area | Works on the lattice for each direction separately (E52). |
| Horizon behaves like a sticky film with viscosity | Black hole membrane, η/s = 1/4π | An identity of the maths, not a prediction (E52). |
| Schrödinger equation rewritten as a fluid (Madelung 1926) | One quantum particle | Exact for one particle. Not yet used in this repo. |

**What has failed or is missing [known]:**

1. **No field law for the flow.** Nobody has derived, from the substrate itself, the rule that tells the flow how fast to move near a mass. We borrowed it from GR (r53, E53).
2. **Inside matter, one flow is not enough.** Inside a star, the borrowed rule pushes outward at twice Newton's strength. The medium also needs a *clock-rate field* (E53, S1).
3. **Flows don't simply add.** Two masses are not two rivers added together; the error is about 95 % (E53, S3).
4. **"Pull from where the source used to be" is ruled out** by the binary pulsar, by a factor of about six billion. The medium must carry momentum, so the pull aims at where the source *is now* (E53, S4).
5. **The cubic lattice is lopsided.** The thermodynamic route to Einstein's equation gives a gravity strength that changes by 27 % with direction (E52). The real world shows no such effect.
6. **Every particle species must see the same speed of light** to 1 part in 10¹⁵. The medium has no reason yet to make them agree (E9, E48, E49).
7. **No local fluid in 3D space can reproduce quantum entanglement** (Bell's theorem; repo audit a03).

So the honest picture today: **the outside of a single, still star works; almost everything harder needs a missing ingredient.** The agenda below is organised around finding those ingredients one at a time.

## 3. The method (your instinct, written as rules)

Schwarzschild found his solution by putting the simplest possible thing in empty space and asking what the equations force. We follow the same ladder, one rung at a time:

1. **Empty medium.** What does "nothing" look like? A still, uniform substrate.
2. **One still point mass.**
3. **One still star, inside and outside.**
4. **One spinning mass.**
5. **Two masses.**
6. **A mass that changes or explodes** (history of disturbances).
7. **Waves travelling through the medium** (gravitational waves, light).
8. **A horizon and its heat** (thermodynamics).
9. **A quantum particle moving in the medium.**

At every rung: **add the thing → simulate → observe → write down the equation that describes what you saw → compare with a measurement → keep or kill.** We do not climb a rung until the one below passes. Rungs 1–2 pass; rung 3 fails (problem 2 above). So that is where we are stuck.

Repo honesty rules still apply: compare with real measurements and their error bars, never tune a number to hit a target, and count every formula tried.

## 4. The questions, in priority order

Each question has: **why it matters**, the **hypothesis**, the **simplest test**, the **equation to derive**, and **what would kill it**.

---

### Q1. What rule tells the medium how to flow? (the keystone) — PRIORITY 1

**Why it matters.** Every other gravity result depends on it. At present we copy the rule from GR, which makes the whole programme circular.

**Hypothesis.** A superfluid substrate has two fields: a *flow speed* v and a *local wave speed* c_s (which acts as the local clock rate, the "lapse"). Their own equations of motion (conservation of stuff plus a pressure law) force the GR constraint law  (1/r²)·d(r v²)/dr = 8πGρ  outside matter, and the right clock rate inside. [guess]

**Simplest test (simulation).** Rung 3: a still, uniform-density star in a compressible superfluid (the Gross–Pitaevskii medium already built in r33). Solve for the steady flow and the sound speed inside and outside. Compare the effective space-time with Schwarzschild's exact interior solution (1916) and the TOV equation.

**Equation to derive.** Start from a superfluid Lagrangian (phase φ and density n). Find the conditions under which the steady equations reduce to:
- the Hamiltonian constraint above, *and*
- a lapse equation that matches the Schwarzschild interior (or TOV).

Also find whether the "sink" that removes substrate at a mass is forced or must be put in by hand.

**What kills it.**
- The medium's own equations give a law that is screened (falls off faster than 1/r), as the original "density dip" gravity was (audit a04). Then the flow picture needs GR as an input and is a re-description, not an explanation.
- The interior cannot match a real star's measured mass–radius relations (e.g. neutron stars) without a free function chosen by hand.

**Effort.** Medium: mostly pen-and-paper plus a 1D radial solver. [guess]

---

### Q2. Is the substrate the same in every direction? — PRIORITY 2

**Why it matters.** The cleanest thermodynamic route to Einstein's equation (Jacobson 1995) works only if the medium's entanglement is the same in every direction. A cubic lattice fails by 27 % (E52). Any regular crystal will fail in some way.

**Hypothesis.** A *random* substrate (points scattered at random, like a causal set; r19, r24) averages the direction dependence away, so a single gravity strength G emerges. [guess]

**Simplest test (simulation).** Repeat the E52 measurement of entropy per unit area for cuts at many angles on a randomly scattered (Poisson) lattice in 2D, then 3D. Average over many random samples.

**Equation to derive.** The entropy per area η(θ) as a function of angle, with its spread from sample to sample. Then G(θ) = 1/(4ħη(θ)).

**What kills it.**
- The direction dependence stays larger than the measured limits on a direction-dependent G. Solar-system and pulsar tests limit the relevant "preferred direction" parameters to roughly 10⁻⁹ or better [to check: PPN α₂, Shao & Wex 2013].
- Sample-to-sample noise is so large that a single random substrate gives a lumpy, position-dependent G.

**Effort.** Small to medium; extends existing code (r57). [guess]

---

### Q3. How do two masses, and spinning masses, work? (momentum in the medium) — PRIORITY 3

**Why it matters.** Rivers don't add (E53, S3), and the binary pulsar demands that the medium carry the source's momentum (E53, S4). This is where "fluid gravity" either becomes real fluid dynamics or falls apart.

**Hypothesis.** The substrate's flow has a swirling part (vorticity) set by the moving or spinning source. This swirl is gravity's "magnetic" part (frame dragging), and it makes the pull aim at the present position. [guess]

**Simplest tests (simulations), in this order.**
1. **One spinning mass (rung 4).** Add swirl to the river (the "twisting river" form of the Kerr black hole; Doran 2000, Hamilton & Lisle 2008). Compute frame dragging on a gyroscope in Earth orbit.
2. **Two sinks in a real compressible fluid (rung 5).** Two "drains" in a simulated superfluid, not two GR rivers added. Measure the force between them and whether it is attractive, 1/r², and the same for any composition. This is the old Bjerknes experiment, already in the E9 queue.
3. **Two moving sinks.** Does the force point at the present or past position?

**Equation to derive.** The equation for the swirl (a "gravitomagnetic" field) from the medium's momentum conservation, and the nonlinear rule for combining two sources.

**What kills it.**
- Frame dragging off from Gravity Probe B: 37.2 ± 7.2 milliarcseconds per year [to check]. Geodetic effect 6601.8 ± 18.3 mas/yr [to check].
- Two drains attract with a strength that depends on what they are made of (breaks universal free fall, tested to about 10⁻¹⁵ by MICROSCOPE [to check]).
- Moving drains reproduce the pulsar decay with the wrong sign or size. Observed/GR ratio for PSR B1913+16: about 0.998 ± 0.002 [to check against Weisberg & Huang 2016].

**Effort.** Large: needs a 2D/3D fluid solver. Test 1 is small. [guess]

---

### Q4. Is gravity literally a heat effect? (thermodynamics ↔ gravity) — PRIORITY 4

**Why it matters.** This is the direct form of your question about thermodynamics. If the pull of gravity is the medium's tendency to increase entropy (Verlinde 2010) or its heat balance at horizons (Jacobson 1995), then heat and gravity are one thing.

**Hypothesis.** On the substrate, moving a lump of energy a small distance Δx towards a boundary changes the boundary's entropy by ΔS = 2π·(mcΔx/ħ) (Verlinde's step), and the temperature is the same in every direction. [guess]

**Simplest tests (simulations).**
1. On the r14/r47 lattice, place a lump of energy at distance d from a boundary, move it by Δx, and measure the change in entanglement entropy.
2. Repeat the r47 temperature check with a *tilted* boundary in 2D, to see if the temperature also depends on direction (open from E52).

**Equation to derive.** ΔS(Δx, m) on the lattice, and T(θ). If both depend on direction in the same way, the gravity strength may still be direction dependent; write down exactly how.

**What kills it.**
- ΔS is not proportional to Δx, or not proportional to the lump's energy.
- Verlinde's 2016 version predicts specific lensing around galaxies; published tests found tension with it (Brouwer et al. 2017, 2021; Lelli et al. 2017) [known]. Any version we build must avoid those failures.

**Effort.** Medium; extends r47. [guess]

---

### Q5. Is quantum behaviour a fluid behaviour? — PRIORITY 5

**Why it matters.** This is the quantum half of your question, and the repo has worked on it least.

**What is already known [known].**
- The Schrödinger equation for one particle is exactly a fluid with an extra "quantum pressure" (Madelung 1926). Its vortices come in whole-number steps, like a superfluid's.
- Bouncing oil droplets on a vibrating bath copy some quantum behaviour (Couder & Fort 2006), but not all.
- Bell's theorem: no fluid living only in ordinary 3D space can produce entanglement's correlations. For two particles, the Madelung fluid lives in 6 dimensions, not 3.

**Hypothesis.** Single-particle quantum behaviour *is* the substrate's fluid behaviour; entanglement needs one extra ingredient that is not a 3D flow (E7 suggested an instantaneous, non-signalling link). [guess]

**Simplest tests.**
1. Simulate a quantum particle as a small disturbance (a "lump") moving through the superfluid substrate. Does it show interference in a double slit when only the medium carries the wave?
2. Write the two-particle Madelung fluid and identify exactly which term cannot be written as a flow in 3D space.

**Equation to derive.** The term in the two-particle quantum fluid that couples the two particles' positions (the non-local quantum pressure), and the minimum extra structure the substrate needs to carry it.

**What kills it.**
- A 3D local substrate model that violates the Bell/CHSH limit would contradict a theorem, so any such "success" means a bug.
- The lump cannot reproduce measured double-slit patterns for electrons or molecules without adding the wave function by hand.

**Effort.** Test 2 is small (pen and paper). Test 1 is medium. [guess]

---

### Q6. Does the medium flow like the fluid seen at horizons? (viscosity) — PRIORITY 6

**Why it matters.** The fluid/gravity duality (Minwalla et al. 2008) shows that Einstein's equations near a horizon *are* the Navier–Stokes equations of a fluid with η/s = 1/4π. If the substrate itself is that fluid, the "same thing" claim is much stronger.

**Hypothesis.** The substrate is a strongly coupled fluid with η/s close to 1/4π, like the quark–gluon plasma or a unitary Fermi gas. [guess]

**Simplest test.** Compute η/s of the r33 Gross–Pitaevskii medium (its normal, non-superfluid part), and near an analogue horizon.

**Equation to derive.** η/s of the medium as a function of its coupling.

**What kills it.** A weakly coupled substrate gives η/s ≈ 6900/λ², far from 1/4π (E52). If the substrate must be weakly coupled for other reasons (for example to keep light massless), then the medium is not the horizon fluid and the duality is only a mathematical resemblance.

**Effort.** Medium. [guess]

---

### Q7. Is motion a record of past disturbances? (your "history" idea) — PRIORITY 7

**Why it matters.** It is your own idea: things move because something disturbed the substrate before (a supernova, the galaxy's black hole), and later sources add their own effect.

**What is known [known].**
- History survives in the motions of bodies, not as a lingering pull (E53, S2).
- GR does have a real *memory effect*: after a gravitational wave passes, space stays permanently stretched by a small amount (Christodoulou 1991). That is a literal "record of past disturbance" in the medium.

**Hypothesis.** The substrate's permanent strain after a disturbance is the same as GR's memory effect, possibly with a different size if the medium has its own stiffness. [guess]

**Simplest test.** Compute the memory left by an asymmetric explosion and by a black-hole merger in the medium model, and compare with GR's formula.

**Equation to derive.** Permanent strain Δh after a burst, in terms of the energy radiated and its direction pattern.

**What kills it.** The medium predicts a memory different from GR's, and gravitational-wave detectors rule it out. Memory has not been clearly detected yet [to check], so this may become a prediction instead.

**Effort.** Small to medium. [guess]

---

### Q8. Why does every particle see the same speed of light? — PRIORITY 8 (parked unless Q1–Q3 pass)

**Why it matters.** In a medium, each kind of wave has its own speed. Real particles all share one speed limit to 1 part in 10¹⁵. Without a reason for that, the medium picture cannot hold matter.

**Hypothesis.** All particles are excitations of the *same* field of the substrate, so they share one sound speed by construction. [guess]

**Simplest test.** Find a lattice model where at least two different kinds of excitation (for example a "light" wave and a "matter" particle) share the same speed exactly, without tuning.

**What kills it.** Every model needs a tuned number to make the speeds agree (the situation after r45 and r52).

**Effort.** Large and open-ended. [guess]

---

## 5. Parked (off the main question for now)

These are in the repo but do not bear on "fluid + heat = gravity + quantum". I suggest leaving them alone until the questions above have answers:
- Mass formulas, Koide relation, the 1/137 value of α.
- The cosmological constant from the number of particle species.
- Dark matter as knots, inflation from a two-component medium.

## 6. Suggested order of work

| Step | What | Rung | Size |
|---|---|---|---|
| 1 | Q1: derive the flow rule from a superfluid Lagrangian; still star inside and out | 3 | medium |
| 2 | Q2: direction test on a random substrate | 8 | small–medium |
| 3 | Q5 test 2: the two-particle quantum fluid term (pen and paper) | 9 | small |
| 4 | Q3 test 1: spinning mass, frame dragging | 4 | small |
| 5 | Q3 tests 2–3: two drains in a real fluid | 5 | large |
| 6 | Q4: Verlinde step and tilted temperature on the lattice | 8 | medium |
| 7 | Q7: memory effect | 6–7 | small–medium |
| 8 | Q6: η/s of the medium | 8 | medium |
| 9 | Q8: one light cone | 7 | large |

Steps 1–3 can start in parallel; they don't depend on each other. [guess]

## 7. Questions for Shivam before anything runs

1. Is the priority order right? In particular, do you want the quantum side (Q5) moved up, since it has had the least work?
2. Should we keep the strict ladder (no rung until the one below passes), or work on several rungs at once?
3. Do you agree with parking the mass formulas, Λ and dark matter?
4. Is there a question missing that you care about?

## References (all named above)

Schwarzschild 1916; Madelung 1926; Unruh, PRL 46, 1351 (1981); Visser, CQG 15, 1767 (1998); Jacobson, PRL 75, 1260 (1995); Verlinde, JHEP 04 (2011) 029; Bhattacharyya, Hubeny, Minwalla & Rangamani, JHEP 02 (2008) 045; Kovtun, Son & Starinets, PRL 94, 111601 (2005); Doran, PRD 61, 067503 (2000); Hamilton & Lisle, Am. J. Phys. 76, 519 (2008); Christodoulou, PRL 67, 1486 (1991); Couder & Fort, PRL 97, 154101 (2006); Weisberg & Huang, ApJ 829, 55 (2016); Brouwer et al. 2017, 2021; Lelli et al. 2017. Repo: E7, E9, E48, E49, E52, E53, r14, r19, r24, r33, r47, r53, r57, r58, audit a03, a04.
