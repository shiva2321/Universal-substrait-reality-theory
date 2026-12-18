"""r405: a0 as cosmic-horizon temperature. Standalone (numpy only). Flat LCDM Om=0.315, H0=67.4 (also 73)."""
import numpy as np
c=2.998e8; Mpc=3.0857e22
def H(z,H0=67.4,Om=0.315): return H0*np.sqrt(Om*(1+z)**3+1-Om)
def q(z,Om=0.315):
    Omz=Om*(1+z)**3/(Om*(1+z)**3+1-Om); return Omz/2-(1-Omz)
cH0=lambda H0: c*H0*1e3/Mpc
a0_meas=1.06e-10
print("== 1. Does equal temperature give a0? ==")
for H0 in (67.4,73.0):
    a=cH0(H0); print(f"H0={H0}: cH0={a:.3e}  cH0/2pi={a/2/np.pi:.3e}  cH0/6={a/6:.3e}  a0/cH0={a0_meas/a:.3f} (1/2pi=0.159)")
print("Unruh T=hbar a/(2 pi c k); dS T=hbar H/(2 pi k): equal at a=cH0 =",f"{cH0(67.4)/a0_meas:.2f}","x a0_measured (= 2pi would be 6.28)")
print("Deser-Levin T_eff^2 ~ a^2+(cH)^2: at a=a0 the Unruh part is",f"{(a0_meas/cH0(67.4))**2*100:.1f}% of T^2")
print("\n== 2. Three redshift laws, a0(z)/a0(0) ==")
print(" z    H/H0   Hsqrt(1-q)/..  const(Lambda)")
for z in (0,0.5,0.9,1.5,2.0,2.3,4.0):
    r1=H(z)/H(0); r2=H(z)*np.sqrt(1-q(z))/(H(0)*np.sqrt(1-q(0))); print(f"{z:3.1f} {r1:6.2f} {r2:8.2f} {1.0:8.2f}   q={q(z):+.2f}")
print("q-form today a0 = cH0 sqrt(1-q0)/2pi =",f"{cH0(67.4)*np.sqrt(1-q(0))/2/np.pi:.3e}")
print("\n== 3. Predicted offsets if a0 ~ H(z) ==")
for z in (0.9,1.5,2.3):
    E=H(z)/H(0); print(f"z={z}: E={E:.2f}; BTFR at fixed v: M lower by {np.log10(E):.2f} dex (or v at fixed M higher by {E**0.25:.2f}x = {np.log10(E)/4:.3f} dex)")
print("\n== 4. phantom-DM fraction at g_N, RAR nu(y)=1/(1-exp(-sqrt y)) ==")
nu=lambda y:1/(1-np.exp(-np.sqrt(y)))
for gN in (1,3,5,11):  # in units of today's a0, Newtonian accel of the baryons at R1/2
    row=[]
    for E in (1,1.78,2.96):
        row.append(nu(gN/E)-1)
    print(f"g_N={gN:>2} a0: zeta(a0)={row[0]:.2f}  zeta(1.8a0)={row[1]:.2f}  zeta(3a0)={row[2]:.2f}")
