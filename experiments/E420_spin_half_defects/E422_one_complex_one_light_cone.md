# E422: Do a photon and a fermion share one light speed on a random 3D mesh?  (2026-12-15, r428)

**Plain answer.** If both are built from the *same* cell complex (same exterior derivative d, same metric), they share one speed automatically; any gap is a grain-scale effect that shrinks as the mesh gets finer. If the fermion has its own independent hopping amplitude (the plain Levin-Wen string-net), the two speeds are two free numbers and must be tuned to the 1e-15 Lorentz bound (about 50 bits), unless a mechanism locks them. So the string-net route needs the "one complex" form.

## What r428 did
Random 3D Delaunay mesh of Poisson points in a unit cube (points added on the faces so the hull is the exact cube). Two sectors on the same mesh:
- photon: Whitney 1-form curl-curl, perfectly conducting walls (omega^2 = pi^2(m^2+n^2+p^2), lowest nonzero 2 pi^2, 3 modes);
- "fermion component": the 0-form sector of a Dirac-Kahler fermion (D^2 = Hodge Laplacian), Neumann walls (lowest nonzero pi^2, 3 modes).

| N points | tets | scalar c^2 error (3 modes) | photon c^2 error (3 modes) | c_photon / c_scalar |
|---|---|---|---|---|
| 500 | 4722 | +3.98, +4.15, +4.20 % | -1.08, -0.60, -0.54 % | 0.9764 |
| 1000 | 8852 | +2.91, +3.02, +3.04 % | -0.59, -0.56, -0.36 % | 0.9829 |

N = 2000 did not finish in 25 min (shift-invert solve too slow in this script), so there is no third point: the trend (2.4 % to 1.7 %, about N^-0.5) is two points only.

## Reading
- Both sectors converge to the same exact c = 1; the random mesh does not tilt either (splitting inside a triplet 0.2 to 0.6 %, falling with N). A random substrate does not by itself give a preferred direction.
- The residual speed difference of 2 % falling with N is a finite-grain effect of the numerical method (opposite signs for the two sectors are method artefacts), not a physical prediction; it only shows nothing is locked *beyond* what discretisation does. In a real medium a grain-scale difference would be a dimension-6 effect, suppressed by (a/lambda)^2; for a Planck grain and TeV waves this is ~1e-32, far below the bound. So the one-complex form is safe.
- It does NOT show the fermion of the string-net is a Dirac-Kahler fermion. Levin-Wen's hopping is independent of the photon stiffness. Making them the same is an extra assumption.

## Verdict and next
Light-cone sharing is natural only if photon and fermion come from one complex; plain string-net leaves the ratio free (50 bits). Real Dirac-Kahler *fermions* with Pauli statistics (not just their spectrum), the 3D bosonization, and doublers on the random complex (Dirac-Kahler gives 4 tastes in 4D) are not built. Next: a 3+1 causal-set sprinkling instead of a spatial mesh; a faster eigen-solver (LOBPCG or a coarser pencil) to get N >= 4000.
