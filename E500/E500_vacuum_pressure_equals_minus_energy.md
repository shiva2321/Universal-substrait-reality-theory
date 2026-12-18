# E500 Why would vacuum pressure equal minus its energy? (grain rules)

Short answer: rho+P=0 is NOT forced by version A. It IS forced in version B only if the energy is extensive in the grain count and volume is the grain count. Both are inputs, not results.

## The one-line derivation (what P=-rho really needs)
P = -dE/dV. If E = eps*N and V = ell*N (grains are created, each with fixed energy and volume), dE/dV = eps/ell = rho, so P = -rho exactly. Nothing else is needed. If instead N is fixed and the medium is stretched, P = -d(E/N)/d(a) which is zero at equilibrium (no container), so P = 0 (dust-like), rho+P = rho.

## Numbers (r505, 1D Morse-bond chain, hbar=m=1)
- Stretch at fixed N: equilibrium P = -0.036 vs rho = 5.35 (w = -0.007 ~ 0). Medium at rest holds no pressure. rho+P = rho.
- Zero-point energy alone (fixed stiffness): w = +1.5 here (P = 9.5, rho = 6.4), so the zero-point sum is radiation-like or worse, never -1. Lattice cutoff does not give P=-rho.
- Grain creation (B-like counting): P = -rho exactly by construction.
- Sprinkled causal set (2D, invariant cutoff): pair-vector tensor estimator is NOT eta-proportional in finite samples: T00 ~ T11 (null-dominated, ratio 1.00) and T01 grows with boost (0.3e5 to 1.1e5). The symmetry argument says the ensemble mean is eta-like, but the estimate is dominated by near-light-cone pairs with huge variance (the known causal-set nonlocality problem). No numerical confirmation of P=-rho; the estimator was poor (honest limit).

## Verdict
- A: P=0 at rest, so a bag/dark-energy role needs an extra assumption (this matches E200: A has no reason for w=-1).
- B: P=-rho follows from two inputs: Lorentz invariance (T proportional to g, no preferred vector) plus counting (volume = N). Size is not fixed (E300-E306).
- So "vacuum P=-rho" is a fingerprint of creation-type medium (B or unimodular-like), not a derived fact. Mild push toward B again; not decisive.
- Open: a growth rule where each new grain carries fixed energy (not derived from grain rules either). Better estimator for B stress not done.
