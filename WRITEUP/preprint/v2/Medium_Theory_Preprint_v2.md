# Is space a medium? What we tried, what held up, and what did not

**Author:** Shivam (ideas and direction)
**Calculations and drafting:** done with Claude (Anthropic), an AI research assistant, under the author's direction
**Version and date:** v2.0, 16 December 2026
**Status:** not peer reviewed. This is a request for criticism, not a claim of discovery.

---

## Abstract

We started from a simple question: are fluid dynamics and thermodynamics the same thing as gravity and quantum behaviour, deep down? Is space a kind of medium, and is gravity what things feel from its motion?

After about 50 numbered checks, our honest answer is: not in the literal sense. General relativity can be written exactly in "medium words" (a flow, a clock rate and a texture), but that is a known rewriting of general relativity, not new physics. Fluids and gravity match exactly at horizons, as the analogue-gravity community has shown, but that is a match in how waves behave, not the same underlying law. We did not derive a single number of the Standard Model or of cosmology. About 40 ideas we tried are ruled out, each with a reason. Two versions of a "substrate" survive, and each has a cost we cannot yet pay. One of them (A) looked like it made a sharp cosmic-ray prediction, but a last check (protons on the grain too) showed that the test is not clean: it only works if protons are protected from the grain, which nothing in the theory explains. So today we have no forced, testable prediction, and we say so.

We wrote this to be checked. Section 9 lists what we would most like help with.

**Keywords:** analogue gravity, emergent gravity, thermodynamics of spacetime, causal sets, Lorentz violation, ultra-high-energy cosmic rays.

---

## 1. Why this paper exists, and how to read it

One of us (Shivam) is not a professional physicist. The idea that space might behave like a medium, and that gravity might be a side effect of how that medium moves, came from thinking, not from a textbook. Claude was used to turn the idea into calculations, run them, and try hard to break them. This paper is the result: a status report, with the failures included.

We tried to be strict with ourselves. Every result carries one of these labels:

- **[exact]**: algebra we checked by hand or in exact arithmetic.
- **[computed]**: a number from our own code. Most of these are small toy models (one or two dimensions), and we say so.
- **[established]**: published physics that we used.
- **[typed in]**: a number or choice we put in by hand. These are inputs, not predictions.

We also adopted a rule early on: *if a formula only matches a number, price it before believing it* (section 5). Several things we were excited about did not survive that rule.

Numbers like "E52" or "E550" are our internal step labels. Each step has a script and its printed output, so any number here can be re-run.

---

## 2. What gravity looks like in "medium words"

### 2.1 The translation

Einstein's gravity can be written in a form that splits spacetime into space plus time (the ADM form). In that form there are three pieces. We read them as a medium would:

- the **shift** is a *flow* (how space streams past observers),
- the **lapse** is a *clock rate* (how fast local time ticks, which is also the local wave speed),
- the **spatial metric** is a *texture* (a strain-like thing that carries gravitational waves).

In symbols, the line element is

$$ds^2 = -N^2c^2\,dt^2 + h_{ij}\,(dx^i + N^i dt)(dx^j + N^j dt),$$

with $N$ the clock rate, $N^i$ the flow and $h_{ij}$ the texture. This is **[exact]** for any solution of general relativity. It is also **[established]**: it is the standard ADM form, and the black-hole version is the "river model" (Painlevé–Gullstrand coordinates).

**Worked example (a non-rotating black hole).** In these coordinates the line element is

$$ds^2 = -c^2dt^2 + (dr + v\,dt)^2 + r^2 d\Omega^2,\qquad v(r)=c\sqrt{r_s/r},\qquad r_s=\frac{2GM}{c^2}.$$

Space is flat and has the same clock rate everywhere. It simply *streams inward* at speed $v$. Light moves at $c$ relative to the stream, so its speed seen from far away is

$$\frac{dr}{dt} = -v \pm c .$$

At $r=r_s$ the stream reaches $c$, and outgoing light stands still. That is the horizon (Figure 1). For the Sun, $r_s = 2GM/c^2 = 2.954$ km.

![Figure 1. The river model of a non-rotating black hole. Left: the inward flow speed of space, which reaches the speed of light at the horizon. Right: speed of outgoing and ingoing light as seen from far away. Outgoing light stops at the horizon and goes backwards inside it. Exact for general relativity (we plotted the formulas above).](figs/f1_river.png){width=100%}

### 2.2 What this does and does not tell us

We want to be clear: because this is just general relativity rewritten, matching measurements is *consistency, not evidence for a medium*. We did not understand this at first, and earlier drafts overstated it.

What the translation does tell us is a short list of things any real "substrate" would have to be like:

1. The flow and the clock rate are fixed instant by instant by the texture and the matter. Only the texture has its own dynamics, and its waves are gravitational waves.
2. An ordinary fluid (conserved density and flow, ordinary fluid equations) cannot reproduce the gravity of a mass, nor gravitational waves, **[exact] inside the ansatz we used** (steady, barotropic, irrotational, spherical). Outside that ansatz it is not a theorem.
3. Gravity-as-flow needs one number ($\lambda$) to be exactly 1. That is the same as saying gravity travels at the speed of light.
4. If matter is made of waves in the medium, then $E=mc^2$ requires that *all* those waves share one light cone.
5. Experiment allows any extra, truly fluid-like flow to contribute at most about $10^{-7}$ of gravity.

### 2.3 Fluid and gravity at horizons

For waves near a horizon, a flowing fluid and a black hole really do behave identically. This is the old analogue-gravity result (Unruh, Volovik, Visser and others). We confirmed it again (E410 to E412). But it is a match in the *wave sector*. A medium that reproduced all of general relativity would have to be strongly interacting. It cannot be a weakly interacting classical fluid like water.

---

## 3. Thermodynamics and gravity

### 3.1 The known argument

Jacobson (1995) showed that Einstein's equation follows from one thermodynamic rule applied to every local horizon:

$$\delta Q = T\,\delta S,\qquad T=\frac{\hbar a}{2\pi c k_B},\qquad \delta S=\eta\,\delta A .$$

Here $\delta Q$ is heat flowing through the horizon, $T$ is the Unruh temperature seen by an accelerating observer, and the entropy is proportional to horizon area with a constant $\eta$ per unit area. If this holds for *every* direction, one gets

$$R_{ab}-\tfrac12 R\,g_{ab}+\Lambda g_{ab}=\frac{8\pi G}{c^4}T_{ab},\qquad G=\frac{c^3}{4\hbar\eta}.$$

So gravity's strength $G$ is set by how much entropy a unit of horizon area carries.

**Worked numbers.** An observer accelerating at $a=9.81\ \mathrm{m/s^2}$ sees $T=\hbar a/(2\pi c k_B)=3.98\times10^{-20}$ K. A solar-mass black hole has Hawking temperature $6.2\times10^{-8}$ K. These are tiny, which is why none of this is felt in daily life.

### 3.2 What we added: a discrete substrate has to be the same in every direction

The argument needs one constant $\eta$ for *every* direction. We asked: what if space is made of discrete grains? We measured the entropy per unit area for cuts through a cubic lattice (E52):

![Figure 2. Entropy per unit area for planar cuts through a simple cubic lattice with one massless field, relative to the (100) cut. Right: the implied Newton constant would depend on direction. Numbers from our script r57.](figs/f2_isotropy.png){width=85%}

- A cubic lattice fails. Entropy per area differs by 27 % between cut directions, so the implied $G$ would differ by about 27 % too (the ratio of $G$ for (100) to (111) is $10.3/8.15 = 1.27$). That is not Einstein's equation.
- A random, evenly spread (hyperuniform) substrate passes at the 0.5 % level in 2D and 3D, **[computed]**, and passes photon-scattering bounds when the couplings follow each cell's own geometry (E57, E59).
- Verlinde's "entropic force" step is exactly the slope of Jacobson's first law, not a separate mechanism (E90).

This is a consistency check of known physics on a discrete substrate. **It is not a new result.**

---

## 4. The idea that mass is trapped energy

A nice picture is that mass is energy trapped by the medium's pressure. For a bubble of volume $V$ held in by a vacuum-like pressure $B$, the total energy is

$$M c^2 = 4BV,$$

and weight equals inertia automatically. This is **[exact]** for any such bag. But we must be honest: **this is the MIT bag model** from 1974 with a fitted bag constant. It is a real description of protons and neutrons (about 99.9 % of everyday mass), but as established QCD, not as something we derived from a medium (E190 to E193). Also, "$B$" meant three unrelated scales in different places in our early notes.

Two checks on what pressure can do the trapping:

- The pressure must be *vacuum-like*, $\rho + P = 0$. A fluid at rest breaks weight = inertia by at least 50 percent, and the equivalence principle by about 12 orders of magnitude **[computed]** (E192).
- $\rho+P=0$ follows if each newly created grain carries a fixed energy and volume **[exact]**, but that creation rule is an *input* (E500).

---

## 5. What we did not get: the typed-in list

This is the section a referee will care about most.

- **Every Standard Model parameter.** Lepton and quark masses, mixings, the three gauge couplings, the Higgs scale. The medium predicts none of them.
- **The integer 3** (colours, generations). The charge-in-thirds pattern comes out of anomaly cancellation once the hypercharges are set, but 1, 3 and 5 colours all pass (E520).
- **Dark energy.** A constant $\Lambda$ or a constant plus a small ripple. Neither candidate generates its dynamics from its own rules (E250 to E255).
- **$a_0 = cH_0/2\pi$** (the acceleration scale of MOND-like fits). It fits within 0.13 dex, but we found no horizon rule that gives the $2\pi$ (E400, E530).
- **Newton's $G$** from the grain size: not derived (E450).
- **A left-handed weak force.** It needs an orientation put in by hand (E520).
- **The medium's equation of state** (which grains are created, with what energy).

### 5.1 A closer look at one number: Koide's relation

The charged leptons (electron, muon, tau) have masses $0.511$, $105.658$ and $1776.86$ MeV. Koide noticed in 1982 that

$$Q=\frac{m_e+m_\mu+m_\tau}{\left(\sqrt{m_e}+\sqrt{m_\mu}+\sqrt{m_\tau}\right)^2}$$

is extremely close to $2/3$. Using current masses we get $Q = 0.6666605$, and $2/3=0.6666667$, a difference of $6\times10^{-6}$, well inside the tau mass uncertainty (varying $m_\tau$ by $\pm0.12$ MeV gives $Q$ from 0.6666537 to 0.6666673).

**How surprising is that?** We drew 2 million random mass triples, spread evenly in the logarithm between $m_e$ and $m_\tau$. Only $1.4\times10^{-5}$ of them land as close to $2/3$ as the real leptons do, about 1 in 70,000. So it is a real puzzle. But we searched ten equivalent forms of it for a principle and found none (E280 to E288). The best we have is a re-statement: if $\sqrt{m_k}=A\,[1+u\cos(\varphi+2\pi k/3)]$, Koide is exactly $u=\sqrt2$.

![Figure 3. Left: distribution of Q for random mass triples; the red line is the charged leptons (Q = 0.666661, from PDG masses). Right: Q for other triples. Neutrinos cannot reach 2/3 with the measured splittings (maximum 0.585); up and down quarks give 0.887 and 0.743 (E264).](figs/f3_koide.png){width=100%}

Koide's relation does not hold for neutrinos or quarks (Figure 3, right), so a mechanism for it would have to be specific to the charged leptons. Our best attempts at one (a protected zero mode, a ring of folds, a knot energy) either collapse onto the "Compton wall" (see section 7) or reduce to hiding the hierarchy in one other number.

### 5.2 Pricing numerology

When a formula matches a measured constant to 4 or 5 digits, it is usually chance. We built a family of 15.5 million simple closed forms (powers of $\pi$, $e$, 2, 3, 5, 7) and counted how many land near each target (E336). A 4-digit match is routine; for $1/\alpha$, about 1,500 formulas match to $10^{-3}$, the same as for a random number. We price a hit as

$$\text{evidence (bits)} = -\log_2\lambda,$$

where $\lambda$ is the number of hits expected by chance. A hit at the full measurement precision would be worth 12 bits for $1/\alpha$ and 16 bits for $m_p/m_e$, and nothing for constants known only to 1 to 2 percent (Figure 4). Our rule from here on: *worth a look above 10 bits, claim only above 25.*

![Figure 4. Evidence a perfect closed-form match would carry, in bits. Even for the two most precisely known constants a match falls short of the 25 bits we would need to claim anything. For constants known to a percent or two the evidence is negative: nearly any fraction fits.](figs/f7_numerology.png){width=70%}

Applied to our own results: the match $\ln(M_{Pl}/m_e)=51.5$ against $1/\alpha_{\mathrm{grain}}=53.0$ looked striking, but it has a 32 percent chance of happening by luck (about 1.6 bits). We dropped it (E550).

### 5.3 Two sizes we tried to explain and could not

**Gravity's weakness.** In particle units, the strength of gravity between two protons is

$$\alpha_G=\left(\frac{m_p}{M_{Pl}}\right)^2=\left(\frac{0.9383\ \text{GeV}}{1.2209\times10^{19}\ \text{GeV}}\right)^2=5.9\times10^{-39}.$$

Reading this as "gravity is weak because the grain is large compared with the proton" is a reformulation, not an explanation. Three different routes gave a grain size between 0.6 and 6 Planck lengths. We could not pin it down (E450 to E453).

**The size of dark energy.** The measured $\Lambda=1.09\times10^{-52}\ \mathrm{m^{-2}}$ in Planck units is $\Lambda\ell_P^2=2.8\times10^{-122}$. The age of the universe is $ct_0=1.3\times10^{26}$ m, which is $8.1\times10^{60}$ Planck lengths. Then

$$\frac{1}{(ct_0/\ell_P)^2}=1.5\times10^{-122}.$$

So $\Lambda$ is within a factor 2 of "one over the age squared in Planck units". A medium whose creation count is $N\sim(ct_0/\ell_P)^4$ gives $\Lambda\sim1/\sqrt N$, which is the right size. That looks like a success, but it is the old *coincidence problem* in new clothes: it says $\Lambda$ is about $1/t_0^2$, which everyone already knew. Our more careful number is $\Lambda\sqrt V=0.72$ (E300 to E306); it is not a precision test.

---

## 6. The two surviving candidates, A and B

An early framing error that our own audit (E340) caught: **A and B are not two complete, coherent pictures.** The evidence for each is split by sector. We keep the names because their sharpest tests differ.

**A: a substrate with a rest frame.** Space is made of grains with a preferred way of being at rest.

- *Costs.* (i) Every species' speed must be tuned equal to about 1 part in $10^{23}$ if matter is made of substrate waves. (ii) Chemistry data limit a spin-frame coupling to below $2.4\times10^{-25}$. (iii) Structure growth limits the rest-frame flow coupling to about 0.004. (iv) Pressure at rest comes out near 0, not $-\rho$.
- *Prediction.* The grain makes light slower at high energy. We first thought this gave one cheap, sharp test. A last check showed it does not (6.1). It is a conditional test at best.

**B: points random in spacetime (a causal set).** There is no preferred frame, so one light cone comes by symmetry, and relational time and $\rho+P=0$ fit naturally.

- *Costs.* (i) **B has no worked-out dynamics.** The known entropy problem for random causal sets (Kleitman–Rothschild layers) is not solved in our work. This is the most serious weakness of B and we say it first. (ii) Wave propagation was checked only in 1+1 D and for a sourced scalar in 3+1 D. (iii) The "swerve" (random kicks) bound is a rough estimate that overshoots by about 118 orders and has not been redone. (iv) The simplest dark-energy version fails against supernova and DESI data ($\Delta\chi^2\approx1000$); only constant plus small ripple passes. (v) The causal order cannot tell left from right, so chirality needs an extra input.
- *Prediction.* No sharp cheap one. Dark-energy wandering used to be one, but it no longer separates A from B (E255).

### 6.1 The cosmic-ray photon test, and why it is not clean

**First version (E141).** If grains make photons slightly slower at high energy, very-high-energy photons would lose energy to the microwave background differently, and the sky could become transparent to photons above about $10^{19}$ eV. We simulated light on a random grain by putting Maxwell's equations on it. The slow-down coefficient is $\beta=0.0339\pm0.0002$, a bit less than for a scalar wave ($0.0426$). With the grain spacing $a$ that Jacobson's $G$ needs (about $3.15$ Planck lengths $\ell_P$), the photon's slowdown coefficient is

$$\eta=-2\beta\left(\frac{a}{\ell_P}\right)^2=-2(0.0339)(3.15)^2=-0.67 .$$

The Pierre Auger Observatory's bound is $|\eta|<0.0149$ (and only in its proton-rich scenario). So $\eta=-0.67$ is 45 times too big. The Auger bound allows grains no bigger than $a_{\max}=\sqrt{0.0149/(2\beta)}=0.47\,\ell_P$ (if the electron is not slowed). For any grain bigger than about $0.2\,\ell_P$ the sky would become transparent at $10^{19}$ eV (Figure 5, left). In this first version, photons would be about 50 times brighter than in Einstein's picture, so A would be excluded if the proton fraction is high enough:

$$f_{\mathrm{GR}}> \frac{1.6\times10^{-2}}{53}=3.0\times10^{-4},\qquad f_{\mathrm{GR}}=f_p\,\varphi_1 ,$$

with $f_p$ the proton fraction and $\varphi_1$ the photon fraction for a pure-proton population. Figure 6 shows that map.

**What broke it (E581).** In version A, matter is also made of substrate waves. So protons should feel the grain too. We gave the proton a share $\kappa$ of the photon's effect (its dispersion term is $\kappa\eta$ times the photon's) and recomputed photo-pion production, the process that makes the extra photons. The threshold photon energy rises like $\kappa|\eta|E^3/E_P^2$. Result (toy calculation, CMB only):

- Photo-pion production switches off above about $10^{19}$ eV once $\kappa\gtrsim6\times10^{-6}$. The brightening factor at 10 EeV goes from $B=64$ ($\kappa=10^{-7}$) to $B=46$ ($10^{-6}$), $0.33$ ($10^{-5}$) and about $10^{-10}$ ($10^{-4}$) (Figure 5, right).
- A rough parton estimate gives a natural $\kappa$ of 0.03 to 0.3, thousands of times above $6\times10^{-6}$.
- So with a consistent treatment, A does not predict more photons. It predicts *no* photons from proton interactions above about $10^{19}$ eV. That looks the same as "there are no protons up there", which is what Auger's reference fit says. The two effects cancel.

![Figure 5. Left: the smallest photon slowdown |η| that would make the sky transparent at each energy, compared with A's value from the Jacobson grain (0.67) and the Auger bound (0.0149). Right: the photon brightening factor B at 10 EeV when protons inherit a share κ of the photon's grain effect. Above κ of about 6×10⁻⁶ the extra photons vanish. Toy cross section, microwave background only, no transport code (E141, E581).](figs/f4_uhe.png){width=100%}

![Figure 6. The first-version exclusion map (as a function of proton fraction and photon yield). Solid line: today's Auger limit. Dashed and dotted: a limit 3 and 10 times better. **This map holds only if protons are protected from the grain, κ below about 6×10⁻⁶.** Without that, A is not excluded by this route. Probabilities that we quoted in earlier notes were ours, not data.](figs/f5_exclusion.png){width=65%}

**What is left.** The test comes back only if one extra assumption is added: hadrons are protected from the grain by four orders of magnitude relative to light. Nothing in the theory motivates that. The other branch is checkable in principle: protons above about $10^{19.5}$ eV would arrive from beyond 100 Mpc (no GZK horizon), and cosmogenic neutrinos from protons would be absent (GRAND-type detectors could reach a proton fraction of 5 to 10 percent). With the measured proton fraction near zero, there is nothing to see yet. Auger's hadron bounds apply to the other sign of the coefficient, so they do not exclude this branch.

**Caveats.** Toy cross section; microwave background only; no radio or infrared background; no cascades; no source evolution. We did **not** run a transport code (CRPropa or EleCa). $\kappa$ comes from an additive parton picture, and quark and gluon coefficients could differ, which is one more free number. The photon coefficient $\eta=-0.67$ still rests on our grain simulation and Jacobson's spacing.

Current photon limits (95 % CL): 1.6 %, 1.2 % and 3.2 % above 10, 20 and 40 EeV (Pierre Auger Collaboration, last updated 2022).

---

## 7. Ruled out (about 40 ideas, with reasons)

An audit of 38 earlier kills (E270 to E275) reversed none. The ones we think teach the most:

**"Fluid is gravity."** A conserved fluid whose flow is gravity fails to give a mass's gravity (E55) and gravitational waves (E56). A medium with ordinary friction would settle like a pond; the binary neutron star event GW170817 bounds viscosity (E211). Gravity as a resonance between pulsating bodies fails on sign, range and energy bill. A delayed pull from a source's old position is first-order unstable, by a factor of $3\times10^5$ (the properly retarded field is fine, E53, E275). Elastic or solid space needs shear modulus below $10^{10}$ Pa (E150).

**Substrate shape.** A cubic crystal (section 3). Rest-frame clocks ticking together (E60). A rest-frame substrate where matter is also made of substrate waves, unless tuned to $10^{-23}$ (E80, E160). One earlier kill, of a random Poisson substrate, was *withdrawn*: couplings that follow cell geometry pass (E59).

**Cosmic history.** The microwave background as the product of later events or a restless medium is 8 times short in energy (E210). Redshift from random motion or "tired light" fails (E210). Texture-wave radiation as a cure for the Hubble tension closes only 27 to 34 percent and sits 2 sigma above the measured number of radiation species (E322).

**Mass and leptons (the "Compton wall").** If the electron's mass is trapped kinetic energy in a region of its own size, the region has to be $10^3$ to $10^7$ times too large. The same wall kills knot energies, string loops and point-defect clouds (E191, E220, E245, E267, E271). Lepton masses from knot energies or winding integers do no better than random triples (E220 to E222). Tunnelling exponents for 207 and 3477 are matched by 80 percent of random triples (E269). Radiative and Froggatt–Nielsen ladders accommodate 27 to 98 percent of random triples (E266).

**Strings.** A wave-only line is unstable (E246); a Galilean vortex is a Nambu–Goto string only with infinite tension (E240); a Planck-tension string network today would have $G\mu=6$ against a limit of $10^{-7}$ (E247). Strings do fit hadron flux tubes (Regge slope within 5 to 16 percent of lattice QCD), but that is established QCD.

**Dark energy.** The simplest "ever-present Lambda" fails (E182, E250 to E255). A self-tuning vacuum as the *source* of dark energy averages to dust, at 10 sigma (E200).

**Forces and couplings.** A flow-source channel as electromagnetism attracts like with like (E202). Induced gauge couplings have no common cutoff (E332). Closed-form "derivations" of $\alpha$ or $\sin^2\theta_W$ are numerology (E336).

**Other.** Black-hole bounce to a persisting white hole is unstable by a factor $e$ per $3\times10^{-57}$ s for one solar mass (E62 to E66). Several "dark matter as medium" variants collapse to ordinary cold dark matter or add a new scale (E390 to E392). No simple growth rule gave 3+1 dimensions (E470, E491).

**A lead we dropped.** An earlier draft listed a collider-scale "wall scale" of 0.1 to 2.5 TeV (from a left-handed-only weak coupling linked to the light electron). A follow-up on a random 3D medium with hidden layers (E560) found: the light mode and chirality work cleanly, but the prefactor is not universal; disorder sets a floor on the leak; the two light cones are not automatically equal (ratio 0.33 to 0.69); and the bound on the scale ranges from 30 GeV to 3 TeV depending on assumptions. So there is no testable prediction, and we removed it from our list of tests.

---

## 8. Other tests, and one revived idea

Ranked by how sharp and how reachable they are. None is a clean, forced test today. The closest is the cosmic-ray test of A in section 6.1, which is conditional on protons being protected from the grain.

**Neutrino masses, if neutrinos sit on an even ring (E272).** The ring idea failed for charged leptons (they are too hierarchical for it), but neutrinos are less hierarchical, and an even ring fits them. It then predicts a mass sum of at least 0.077 eV (normal ordering) or about 0.1 eV (inverted). From the measured splittings, $\Delta m^2_{21}=7.49\times10^{-5}\ \mathrm{eV^2}$ and $\Delta m^2_{31}=2.513\times10^{-3}\ \mathrm{eV^2}$, the smallest possible sum is 0.059 eV (normal) or 0.100 eV (inverted). DESI DR2 with CMB limits the sum to $<0.064$ eV in $\Lambda$CDM and $<0.16$ eV if dark energy evolves (95 %). So the ring for neutrinos is disfavoured unless dark energy evolves (Figure 7). It predicts no mixing, so it only fixes the masses.

![Figure 7. Sum of neutrino masses against the lightest mass, for both orderings, with the DESI+CMB limits and the even-ring points. The ring needs a sum at or above 0.077 eV (normal) or about 0.1 eV (inverted). The normal-ordering minimum from oscillations is 0.059 eV.](figs/f6_neutrinos.png){width=70%}

**Heavy "family bosons" if Koide holds at the pole through a Sumino-type sector (E273, E284, E285).** They would have masses of a few TeV and a contact scale of about 28 TeV. Crude flavour bounds pushed the sector above 55 to 90 TeV. Those used an older $\mu\to e\gamma$ limit of $4.2\times10^{-13}$. The current MEG II limit is $1.5\times10^{-13}$ (90 % CL). If that bound drove the number and the amplitude is dimension six, the scale rises by $(4.2/1.5)^{1/4}\approx1.3$. This scaling is our estimate and the bounds have not been re-run.

**Others, in short.** Rest-frame flow coupling and structure growth (A, bound near 0.004; needs a Boltzmann-code fit, not done). Cosmic strings (only if found; does not separate A from B). Gravitational-wave memory (does not separate A from B, E204). Non-equilibrium quantum signalling (no known way to find relic non-equilibrium). Wide binaries and the evolution of $a_0$ do not test our theory because $a_0$ is typed in, but they constrain any model using $a_0=cH_0/2\pi$.

---

## 9. Open problems, in the order we would value help

1. **Does B have dynamics?** Kleitman–Rothschild dominance of random causal sets, and whether a sequential-growth or other rule gives a manifold-like, Lorentz-invariant ensemble. Without this, B is a label.
2. **Why 3+1 dimensions?** No simple growth rule gave 4D, and the 4D Benincasa–Dowker action does not select it.
3. **Electron lightness and Koide.** Is there any principle for $u^2=2$ that is not a re-statement?
4. **A left-only force without an extra dimension**, and what a proper hidden-wall construction would look like. Weyl nodes in a helium-3 A-like medium with a gauge field coupled through one node is the untested route.
5. **Dark-energy dynamics** that fit both early and late data from the medium's own rules.
6. **The quantum side.** The Born rule appears only in a two-particle toy. Spin, statistics and a relativistic version are open (a preferred foliation is needed; Dürr et al. is an untested pointer).
7. **$a_0$ and dark matter.** Why $cH_0/2\pi$? Clusters stay short by a factor 1.3 to 2.
8. **Black-hole information.** The medium's memory, $10^{75}$ bits, is too small, and B's area law is unconfirmed.

---

## 10. Caveats we want you to hold in mind

- **Most numerics are small toys** (1D or 2D walls and chains, 2D causal sets, a scalar field), with the physical statement extrapolated. Where a conclusion rests on that, the text says "toy".
- **Some inputs were typed from memory.** A referee audit rechecked about 30 quoted numbers against sources and found none wrong in arithmetic, and one outdated limit ($\mu\to e\gamma$, now updated). For this version we re-read three headline limits in the source papers: MEG II $B<1.5\times10^{-13}$, the Auger photon fractions above, and the DESI DR2 neutrino sums. They match. Other typed limits remain unchecked.
- **Re-run status.** Of 80 scripts re-run in a scratch environment, 46 gave identical results and 9 differed by roundoff or Monte Carlo. 21 did not finish in the time allowed (some of B's wave tests and several dark-energy runs; no physics number changed in those that did run) and 4 failed to start for missing data or packages. A longer re-run of the unfinished ones is pending.
- **About nine corrections in two days.** We revised our own claims several times, including the Poisson-substrate kill (withdrawn), a "most probable" claim for A (retracted), the dark-energy success (shrunk), and a coupling in the repository (1.5 alpha, which should have been 4 alpha). Please weight the numbers accordingly.
- **"Firm" in earlier documents** meant "consistent with all checks so far". Items like the bag mass are established QCD, not something we derived.
- **AI involvement.** Calculations and drafting were done by an AI assistant under the author's direction. Scripts and outputs are kept so any number can be re-run.
- **References** R1 to R17 and R21 to R24 were written from memory by the AI assistant and were not re-fetched in this version. Please check them.

---

## 11. What we would like from you

1. Is "general relativity in medium words" already standard, and under which name (ADM, Painlevé–Gullstrand, analogue gravity, Volovik's tetrad picture)? Is anything in sections 2 and 3 beyond the known literature?
2. Section 6.1: if protons inherit even a small share of the photon's grain effect, photo-pion production switches off and the test becomes degenerate with "no protons". Is that reasoning right? Is there a known reason hadrons would be protected, and which propagation code would you use to check it?
3. Is there a known result on dynamics for random causal sets that settles open problem 1?
4. Is anything we call "ruled out" not, or "typed in" actually derivable?
5. Is the hidden-wall result (section 7) right that no universal number comes out, or is there a cleaner set-up?

Please send comments and corrections to the author.

---

## Reproducibility

Every figure here is produced by `make_figs.py` (distributed with this note) from standard constants and numbers copied from our step notes; the printed numbers are in `numbers.txt`. Per-step scripts and outputs (E52 to E560) are available on request and will be deposited with the archived version.

---

## References

[R1] T. Jacobson, Thermodynamics of spacetime: the Einstein equation of state, Phys. Rev. Lett. 75, 1260 (1995), arXiv:gr-qc/9504004.
[R2] W. G. Unruh, Experimental black-hole evaporation?, Phys. Rev. Lett. 46, 1351 (1981).
[R3] C. Barceló, S. Liberati, M. Visser, Analogue gravity, Living Rev. Relativ. 14, 3 (2011), arXiv:gr-qc/0505065.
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
[R20] MEG II Collaboration, New limit on the mu+ to e+ gamma decay with the MEG II experiment, arXiv:2504.15711.
[R21] D. Dürr, S. Goldstein, T. Norsen, W. Struyve, N. Zanghì, Can Bohmian mechanics be made relativistic?, Proc. R. Soc. A 470, 20130699 (2014), arXiv:1307.1714.
[R22] LIGO/Virgo and Fermi-GBM, GW170817: observation of gravitational waves from a binary neutron star inspiral, Phys. Rev. Lett. 119, 161101 (2017).
[R23] S. McGaugh, F. Lelli, J. Schombert, Radial acceleration relation in rotationally supported galaxies, Phys. Rev. Lett. 117, 201101 (2016), arXiv:1609.05917.
[R24] A. D. Sakharov, Vacuum quantum fluctuations in curved space and the theory of gravitation, Dokl. Akad. Nauk SSSR 177, 70 (1967).

Where each is used: Jacobson [R1]; analogue gravity [R2 to R4]; Verlinde [R5]; ADM and river model [R6, R7]; bag model [R8]; Koide and Sumino [R9, R10]; causal sets [R11 to R15]; Lorentz-violation test [R16, R17]; Auger photon limits [R18]; DESI neutrino sums [R19]; MEG II [R20]; relativistic quantum pointer [R21]; GW170817 viscosity bound [R22]; $a_0$ [R23]; induced couplings [R24].
