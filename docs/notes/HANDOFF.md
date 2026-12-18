# HANDOFF: Reality_Theory project (written 2026-12-16 by Claude for Shivam)

Purpose: if the cloud quota runs out, any other agent (Claude Code, Codex, Gemini, a human) can pick this up from this folder alone.

## 1. What the project is
Shivam's question: are fluid dynamics and thermodynamics one-to-one with (or the same as) general relativity/gravity and quantum theory at the fundamental level? The working picture is "USRT" (Unified Substrate Reality Theory): space is a Planck-scale medium; gravity is a byproduct of the medium's motion; constants are medium fingerprints.
The work is a long series of honest tests. Each test has an E-number (a markdown write-up) and an r-number (a script). Shivam wants plain, short, easy English, bold inventor-style ideas, still tested honestly, and to keep going until results are definitive.

## 2. Where things are (this folder = F:\Reality_theory)
- Your original files (README.md, CLAUDE.md, treatise, audit/, archive/, Video_transcripts/, ...) were NOT touched. Project files that did not exist here were added; identical files were skipped.
- research/ : THEORY_CURRENT.md (consolidated status, read section 0 first), LAB_NOTEBOOK.md, E52-E375 entries, r57-r400s scripts, results/, figures/, data/.
- E400 ... E590 (one folder per later block): E400 a0 horizon temperature; E420 spin-1/2 from defects; E480 constants as fingerprints; E490 electron medium in 4D; E500 vacuum P=-rho; E510 three families from edge modes; E520 left-handed weak force; E530 a0 from the medium; E540 + E570 Hindu texts as metaphor (rounds 1-4); E550 board of the four open problems (figures + index.html); E560 hidden wall test; E580 search for one forced prediction (+E581 hadrons on the grain); E590 brainstorm of four puzzles (may still be running, see section 8).
- dm_e390/ (dark matter as medium superfluid), research_E410/ (fluid/gravity at horizons), research_e460/ (void clocks, constants drift), verification/ (independent re-runs), video_digest/ (YouTube digest), uploads/hearth/ (files you uploaded, named by id).
- WRITEUP/ : Medium_Theory_Honest_Writeup.md/.html, and preprint/ (v1 outdated; v2/ = Medium_Theory_Preprint_v2.md/.pdf, 14 pages, 7 figures, make_figs.py, numbers.txt; HOW_TO_PUBLISH.md). Shivam uploads to Zenodo himself; arXiv needs an endorser. Nothing was published by Claude.
- memory/ : every project memory note exported as markdown (MEMORY.md = index, one file per subject). These are the short verdicts, with caveats and typed-from-memory inputs flagged. Start here for a fast overview.
- claude_project_sync/ : bookkeeping. merge_log.txt lists the one name clash (research/E371_which_extension_gives_a0.md: both versions kept; the cloud copy is in claude_project_sync/research/). _incoming/ holds the transfer archive (part_00..06 = one tar split in 20 MB chunks, plus sha_src.txt with SHA-256 of every cloud file). It is safe to delete _incoming/ once you are happy.

## 3. Theory status in six lines (details: memory/theory-status.md, research/THEORY_CURRENT.md)
- Firm: gravity = exact GR written in medium words (flow = shift, clock rate = lapse, texture = metric). Flow and clock are constraint fields; only the texture has dynamics. One light cone is needed for E=mc^2.
- Horizons: Einstein = Navier-Stokes on the horizon is exact (membrane), eta/s = 1/4pi is an identity. Fluid/gravity duality is one dimension up. So "gravity = fluid" is a translation, not shown as identity; "quantum = classical fluid" is ruled out.
- Two candidates: A = spatial substrate with a rest frame (costs tuning 1e-23, one-loop leak; testable only through UHE photons, and only if hadrons are protected, kappa < 6e-6); B = spacetime-random / causal set (no tuned number, but no dynamics: Kleitman-Rothschild; Lambda is an input). Evidence is split by sector; no winner.
- Ruled out (38+ ideas): conserved fluid, density+flow only, delayed pull, undragged medium, elastic space, cubic crystal, knots/bags/strings/loops as lepton masses (one Compton wall), even ring for charged leptons, void-clock Hubble fix, tired light, etc. None was reversed in the E270 audit.
- Survivors with costs: trapped-energy mass = MIT bag for hadrons (needs vacuum-like pressure); electron lightness only via a protected zero mode (mass = overlap, hierarchy moves into one hidden number); chirality via a wall pair (leak eps_R ~ (m/M)^2).
- No testable, forced, free-knob-free prediction exists yet (E580 ranking).

## 4. Open problems (the four on the board, E550)
1. Electron mass and why three families (Koide u^2=2 has no principle; 16.5 bits of tuning only moved).
2. Dark energy size: Lambda*sqrt(V)=0.72 is age^2, the coincidence problem; P=-rho needs grain creation.
3. Dark matter and a0 = ~cH0/2pi (not derived; a CDM-like sector still needed for the CMB).
4. Why 3+1 D, chirality/left-only weak force, strengths of forces (1/alpha ~ 53 grain coupling not derived).
Cheapest next leads are in memory/prediction-search-e580.md, board-four-problems-e550.md and the "Next" lines of each memory file.

## 5. File-numbering rule (important)
Numbers are assigned centrally in blocks of 10 E-numbers and ~10 r-numbers so parallel threads never clash. ALWAYS check `ls research/` and the E-folders before choosing.
- NEXT FREE BLOCK AFTER THE THREADS NOW RUNNING: E600 / r605.
- Inside older blocks there are free numbers (E582-E589/r587-r594, E591-E599/r600-r604, E561-E569 partly, etc.); see the end of memory/MEMORY.md. Prefer a fresh block to avoid collisions.
- Entry = E###_topic.md; script = r###_topic.py with output r###_output.txt. Later blocks live in their own E###/ folder; early ones in research/.

## 6. How another agent should continue
1. Read memory/MEMORY.md, then memory/theory-status.md, then research/THEORY_CURRENT.md section 0, then CLAUDE.md (repo rules: compare with real measurements in sigma, never tune a constant, separate inputs from outputs, credit prior art, append-only notebook, scripts research/rNN_topic.py).
2. Pick a lead from the "Next" lines. Run the test honestly, report sigma, count look-elsewhere forms, label typed-from-memory numbers. Negative results are results.
3. Save: script + output + E entry in a new block folder; add a line to memory/ (one file per subject, <4 KB); update THEORY_CURRENT.md change log.
4. Style for Shivam: plain short easy English, lead with the verdict, say what is input vs output, no hype.
5. Environment notes: needs numpy scipy sympy matplotlib numba (some: camb, jax, pyscf, finufft, python-flint). Many scripts take seconds to ~1 hour; several cache to results/*.npz (use --replot). The cloud container had no network to arxiv.org from shell (use a browser/WebFetch-like route); SPARC data came from GitHub mirrors.

## 7. Honesty notes
- About 30 quoted numbers were independently recomputed in the E340 audit: none wrong; weak links are framing (A/B split by sector, "firm" bag mass is the MIT bag, B has no dynamics, "fluid = gravity" claims are all translations of GR).
- Some limits were typed from memory (e.g. LEP electron size, DESI numbers, MICROSCOPE); newer ones re-checked: MEG II mu->e gamma < 1.5e-13, Auger photon fractions 1.6/1.2/3.2 %, DESI DR2 neutrino sum < 0.064 / 0.16 eV.

## 8. Known gaps in this copy
- The four-puzzles thread (E590) and other threads were still running when this copy was made (2026-12-16 ~15:00 UTC). Files they add later (and edits to memory notes) are NOT in this copy; re-sync later. The cloud copy had 1172 files when the archive was cut and 1175 at the check-sum listing; the 3 extra are newer.
- Memory notes exported verbatim from the memory store as of the same time.
- Claude-in-cloud-only things not copied: the Claude artifacts (private pages; links are inside memory/writeup-for-physicists.md and memory/board-four-problems-e550.md; the .md/.html sources are in WRITEUP/ and E550/index.html).
