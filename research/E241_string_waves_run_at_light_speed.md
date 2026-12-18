# E241 — Waves on a medium string run at the speed of light (3D lattice test, r246)

*Date: 2026-12-14. Thread "Test strings as waves in the medium". Standalone entry.*
*Files: [`r246_string_waves_3d_lattice.py`](r246_string_waves_3d_lattice.py), [`results/r246_string_waves_3d_lattice.txt`](results/r246_string_waves_3d_lattice.txt), [`figures/r246_string_waves_3d_lattice_overview.png`](figures/r246_string_waves_3d_lattice_overview.png). Cached data: `results/r246_string_waves_3d_lattice_data.npz` (`--rerun` to redo; full run about 100 s).*

## Question

Strings are "waves in a way". If a medium string is bent, does the bend travel as a wave, and at what speed? String theory needs this speed to be the speed of light (tension = energy per length).

## Prior art

Nambu–Goto string: transverse waves at c, because tension equals energy per length. Abelian-Higgs strings follow Nambu–Goto when the bend is long compared with the width (Forster 1974; Vachaspati–Vilenkin; Hindmarsh–Kibble review 1995). Expected, not new.

## What I did

Full 3D lattice Abelian-Higgs medium at the BPS point (e = η = 1, λ = 2), 64³ sites, spacing a = 0.25, a pair of straight strings 8 apart, time stepping velocity-Verlet in temporal gauge with compact plaquette angles. A sinusoidal bend of wavenumber k is set up by a covariant kick, and the string centroid is followed in time; its oscillation frequency ω is fitted.

Checks that the run is sound (computed): lattice tension 0.99704 × 2π (exact 1 at a → 0); energy drift ≤ 1.5e-5; Gauss-law residual ≤ 3.6e-10; a uniform kick moves the string at 0.0986 against 0.1 given (no pinning to the grid).

## Result (computed)

ω against k_lat (the lattice's own z-derivative wavenumber, a property of the grid not of the string):

| k | ω / k_lat |
|---|---|
| 0.393 | 0.99925 |
| 0.785 | 1.00178 |
| 1.178 | 1.00060 |
| 1.571 | 1.00020 |
| 1.963 | 0.99986 |
| 2.356 | 0.99973 |

The wave speed is c to about 0.2 % over all wavelengths from 16 down to 2.7 (in units 1/(eη); the string rms radius is 1.73). Larger bends (amplitude 0.22, nonlinear) give 1.0056, a 0.6 % shift. Finite thickness correction about −0.0003.

## Plain words

A bent medium string carries a wave along itself at exactly the speed of light of the medium, with no dispersion down to wavelengths about 1.5 times the string's own thickness. In that sense Shivam's picture ("strings are waves") is right for the motion ON a string: the string wiggles as a wave.

Status: **computed, 0.2 % agreement; expected result confirmed on a real 3D lattice.** The lattice speed is the medium's light speed by construction (relativistic medium); a Galilean medium behaves differently (E242).

## References

Forster, Nucl. Phys. B81, 84 (1974); Hindmarsh & Kibble, Rep. Prog. Phys. 58, 477 (1995). E240, E242, E71.
