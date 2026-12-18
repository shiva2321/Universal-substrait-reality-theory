<a id="e475"></a>
## E475 — The bigger dimension run: parallel tempering up to N = 256 (2026-12-15)

*Scripts [r480](r480_parallel_tempering_posets.py) (sampler), [r481](r481_pt_energy_check.py) (energy and equilibration check); results `results/r480_*.txt`, `results/r481_*.txt`. Follow-up to E470 (which sampled N ≤ 96 with a slow action update).*

### Short answer (plain words)
**Worse for the idea, and clearer: a flat 4D spacetime is not the lowest-energy state of the standard action, and the sets the action does prefer are two-layer, not space-like.** This holds at N = 48 to 256 with 14 temperatures, and the run is equilibrated.

- **Method** [computed]: weight exp(−(S₄ + μ·links)/T), the sign that is unstable against Kleitman–Rothschild without the link term (σ = +1); link add/remove moves; the action is updated incrementally (O(N) per move instead of O(N³)); parallel tempering over 14 temperatures from 1 to 12; μ = 1, 4, 8. Equilibration check at N = 96, μ = 4: 3,000 sweeps and 20,000 sweeps agree (r = 0.137 vs 0.143 at T = 2.6, 0.192 vs 0.198 at T = 5.6; height 2 in both).
- **The sets always have height 2** (two layers, a bipartite-like order) at every temperature and size with μ = 4. A 4D sprinkling of the same N has height 4.0, 4.7, 5.3, 6.3 (N = 48, 96, 160, 256). At the temperature where the ordering fraction equals a 4D sprinkling's (r ≈ 0.10, d_MM ≈ 4), the link count per element is 2 to 2.5 times the sprinkling's (13.4 against 6.9 at N = 256) and the height is 2 against 6.3. So the Myrheim–Meyer "dimension 4" of E470 was a layered set that imitates it, not a manifold.
- **Energy check (r481)** [computed]: E/N = S₄/N + μ·N₀/N. A flat 4D sprinkling has 10.3, 14.2, 20.2, 30.4 (μ = 4; N = 48, 96, 160, 256); the coldest tempered state has 1.6, 6.3, 9.5, 14.1, always lower, with r ≈ 0.04 and height 2 to 3. For μ = 1 the lowest state is r = 0.26, height 2 to 3 (E/N −9.9 and −19.2 against sprinkling +3.2 and +6.1). So the action does not even prefer the manifold; **entropy is not what beats it, the energy is lower elsewhere**.
- **μ = 8** gives a nearly empty (r < 0.01) cold phase at N ≥ 160 and the same layered sets above it; swap rates between replicas are ≈ 0 there, so that corner is not equilibrated (stated, not trusted).
- **Not tried:** the opposite sign (e^(+S₄), E470 found layered sets with r = 0.33–0.5), a smeared action (ε < 1), a 2D control against Surya's transition, N > 256.

### What this means
- **M7 gets worse:** the standard way to cure the Kleitman–Rothschild collapse in the literature (a link penalty) trades it for a different non-manifold phase with this action and these moves. The remaining literature hope is the smeared (nonlocal) action, which I did not test.
- **"3+1 D" is an input for B.** For A it was always an input (a lattice).
- Does not decide A versus B (A has no such problem; B's dynamics are open).

### Status
sampler, equilibration check, energy comparison **computed here**; smeared action, other sign at N > 96, N > 256 **not done**.
