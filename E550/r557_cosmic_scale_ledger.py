# r557: how many independent cosmic numbers do Lambda, a0, rho_a0/rho_L really hold? (H0 and OmegaL scan)
import numpy as np, math
c=2.998e8; Mpc=3.0857e22
print("a0 candidates (m/s^2) vs measured a0=1.06e-10 (E370 fit) .. 1.2e-10 (Milgrom)")
for H0 in [67.4,70.0,73.0]:
  H=H0*1e3/Mpc
  for OL in [0.685,0.70]:
    HL=H*math.sqrt(OL)
    print(f" H0={H0}: cH0/2pi={c*H/2/math.pi:.3e}  cH_L/2pi={c*HL/2/math.pi:.3e}  rho_a0/rho_L=1/(12pi^2 OL)={1/(12*math.pi**2*OL):.4f}")
print("spread between H0-type and Lambda-type a0 rule at fixed data: factor %.2f; between H0 values: %.2f; measured a0 range: %.2f"%(1/math.sqrt(0.685),73/67.4,1.2/1.06))
print("=> a0 cannot tell cH0/2pi from cH_L/2pi, and the 'zero-parameter' rule is good to ~15%, not a precision match.")
# count of independent dimensionless numbers once the age scale is given
print("inputs once the cosmic length c/H0 is given: OmegaL (0.69), the factor 2pi (a0), the factor ~1 (Lambda size 0.72). 3 numbers, 0 derived.")
