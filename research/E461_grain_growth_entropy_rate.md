# E461: Expansion as growth of new grains, rate tied to matter's entropy
Scripts: r469 (fit), r470 (f scan). Data: Pantheon+ full cov + Planck theta*(100theta=1.04110+-0.00031), omega_m=0.1430+-0.0011 [typed] + DESI DR2 BAO 6 redshift bins [typed from memory, with correlations; check before quoting]. My theta* and r_d code is approximate (LCDM 0.315/0.674 gives 100theta* 1.0393, r_d 150.6 vs 147.1), absorbed in the fit; comparisons are between models, not absolute.

## Idea in code
Dark-energy density = growth rate of grains, tied to entropy matter produces. Shape of entropy production from the Madau-Dickinson star-formation history (black-hole accretion has the same epoch within ~x2). rho_DE(z)/rho_DE0 = (1-f) + f g(z) with (A) g = cumulative entropy S_cum (0.83 at z=0.5, 0.62 at z=1, 0.25 at z=2) or (B) g = entropy RATE (2.9, 5.8, 8.8).

## Results (chi2 vs flat LCDM 1248.5 with BAO)
- Pure tracking (f=1, all dark energy made by entropy): (A) +54, (B) +940. Dead.
- Mixed with a constant: f(A) = 0.006, 95 % range about -0.3..+0.3 (scan: f=+-0.2 gives +1.6, +-0.4 gives +6 to +7). f(B) = -0.007, 95 % range about -0.03..+0.02 (f=0.02 gives +3.4, 0.04 gives +10).
- So at most ~2 % of today's dark energy can follow the entropy rate, and ~30 % the cumulative entropy. Without BAO the limits are about the same.
- Fixed-share theorem (E302) already predicted this: any past-only rule keyed to history gives a share that is fixed per era; here the rule has an extra problem, star formation peaked at z~2 while dark energy turned on at z~0.5, 5 Gyr too early.
- A growth rate that is fixed per grain (constant grain density) just IS a cosmological constant (dN/dt = 3HN with H const). That is the only version that passes, and it adds no content. Also B's mechanism does not give a rule that sets the constant (E306 stands).
- CPL (w0,wa) fit did not converge from my start (stuck at LCDM); DESI-type evolving dark energy not tested here.

## Verdict
"Rate of grain creation follows matter entropy": ruled out as the main source of dark energy (<~2 % rate-like, <~30 % cumulative-like); passes only as constant. Not a test of A vs B.
