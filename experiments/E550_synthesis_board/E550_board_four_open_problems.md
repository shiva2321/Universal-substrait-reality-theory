# E550: Board of the four open problems (2026-12-16)

Figures: board_fig1.png (the board), board_fig2.png (numbers). Scripts r555-r559 with outputs. Next free: E560/r560 inside block E550-E569/r555-r574 (E570/r575 after).

## Verdict (plain)
None of the four is solved. One is conditional (2), one is partly cracked (chirality inside 4). New this round: one testable-in-principle link, three cross-links that only lower the input count, and one coincidence killed.

1. Electron mass, 3 families: light electron is possible (E290), the number is not predicted. Koide u^2=2 still has no principle. 2026 literature (e.g. arXiv 2606.10060, a quark sum rule) says itself it has "no obvious clue of the mechanism"; Zenodo/preprints.org "derivations" are not peer reviewed and were not counted.
2. P = -rho: exact if grains are created with fixed energy and volume each (P = -dE/dV, E=eps N, V=l N). A at rest gives P~0. So it is a fingerprint of a creation medium, not derived. Conditional.
3. Dark matter, a0: a0 = cH0/2pi fits (0.133 dex) but stays typed in; no horizon rule gives the 1/(2pi). New 2026 data: wide binaries favour Newton over a MOND boost at ~2.5 sigma (arXiv 2602.24035, 2603.11015; one analysis, EFE/selection issues not checked here).
4. 3+1 D, chirality, strengths: no growth rule gives 4D (E491); chirality easy for modes, left-only force costs an orientation input; no coupling derived.

## New calculations
- r556 (cross-link A, problems 1+4): wall pair gives light electron AND left-only coupling with the same exp(-0.8 D). Right-handed leak eps_R = K (m/M)^2 with K=5.5e3 (toy, factor ~10 scatter). Leak ratio tau:electron = 1.2e7, mu:e = 4.3e4, no free parameter. PDG 2020 tau review: |g^V_RR| < 0.17 (95% CL). Wall scale M > 775 GeV (weight reading, eps<0.029), > 320 GeV (amplitude reading); K x10 either way: 100 GeV to 2.5 TeV. At M = 1 TeV: eps_e 1.4e-9, eps_mu 6e-5, eps_tau 1.7e-2. CAVEATS: 1D toy prefactor, a Michel parameter is not literally eps_R, I did not check muon (TWIST) or electron bounds, and the model needs a hidden 4th direction.
- r557 (link C, problems 2+3): a0 = cH0/2pi = 1.04-1.13e-10 (H0 67-73) vs measured 1.06-1.2e-10; a cH_Lambda/2pi rule (0.86-0.94e-10) is x1.21 lower, data spread is x1.13, so a0 cannot choose. rho(a0)/rho(L) = 1/(12 pi^2 OmegaL) = 1.2% is the same statement as a0 = cH0/2pi, not independent. Remaining typed numbers: OmegaL, 2pi, 0.72.
- r555 (link D): ln(M_Pl/m_e)=51.53 vs 1/alpha_grain=53.02 (E450). A near-equal pair (4%) among 4 such logs occurs in 32% of log-uniform random draws (1.6 bits). Not a clue. Rule E336: look >10 bits, claim >25 bits.

## Cross-links (not computed, ranked leads)
B. One hidden layered direction may serve E290 (layered, 18 clean / ~46 random / 64 at Planck) and E520 (Kaplan wall needs a 4th direction). Untested: E491's layers are time-layers (chains), not a spatial direction. First test: build a random medium that is 3D x L layers and check light cone + zero mode + wall chirality together.
E. A pays P=0 and needs tuning but has an orientation; B gets P=-rho but is mirror-blind. No winner.

## What would count as progress next
(1) The combined 3D x layers medium test (B). (2) A fixed-energy-per-created-grain growth rule that gives w=-1 without typing it. (3) Auger/AugerPrime photon fraction (decides A). (4) tau/mu right-handed current limits at 1e-2..1e-4 if someone wants the leak prediction checked properly.
