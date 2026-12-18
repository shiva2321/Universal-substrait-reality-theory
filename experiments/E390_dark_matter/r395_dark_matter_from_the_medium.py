"""r395: arithmetic for 'dark matter is the medium' routes. Run: python3 -I r395_... <out_dir>
Typed-in constants (CODATA/Planck18 rounded). Order-of-magnitude where marked."""
import sys, os, math
import numpy as np
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
log=open(os.path.join(out,"r395_results.txt"),"w")
def P(*a):
    s=" ".join(str(x) for x in a); print(s); log.write(s+"\n")
KPC=3.0857e19; MPC=3.0857e22; C=2.998e8; G=6.674e-11; H=6.626e-34; EV=1.602e-19; GYR=3.156e16
H0=67.4e3/MPC; Om=0.315; rho_c=3*H0**2/(8*math.pi*G); rho_dm=0.265*rho_c
P("mean DM density today: %.3e kg/m^3 (=%.3e GeV/m^3)"%(rho_dm,rho_dm*C**2/EV/1e9))
# ---- 1. condensation window ----
def rc(m_eV,sig):
    m=m_eV*EV/C**2; s=sig*1e3
    return math.sqrt((s**2/(2*math.pi*G))*H**3/((2*math.pi)**1.5*m**4*s**3*2.612))/KPC
P("\n[1] Condensation radius (isothermal halo, kT=m sigma^2, BEC if n lambda^3>2.612)")
P("   r_c scales as sigma^-1/2 m^-2, so galaxy(150 km/s) vs cluster(1000 km/s) differ by only %.2f"%math.sqrt(1000/150))
for m in (0.6,1,2,3,5,8,12):
    P("   m=%4.1f eV: dwarf(30)=%8.0f kpc  L*(150)=%8.0f kpc  cluster(1000)=%8.0f kpc"%(m,rc(m,30),rc(m,150),rc(m,1000)))
Rg,Rc_hi=60.0,300.0
ms=np.linspace(0.3,30,3000)
ok=[m for m in ms if rc(m,150)>Rg and rc(m,1000)<Rc_hi]
P("   window with galaxy condensed out to 60 kpc AND cluster condensed only inside 300 kpc: m = %.1f - %.1f eV"%(min(ok),max(ok)) if ok else "   no window")
ok2=[m for m in ms if rc(m,150)>Rg and rc(m,1000)<100]
P("   same but cluster condensed only inside 100 kpc: m = %.1f - %.1f eV"%(min(ok2),max(ok2)) if ok2 else "   (cluster inside 100 kpc) no window")
# ---- 2. thermalisation ----
P("\n[2] Self-interaction needed to reach equilibrium (Gamma*t>=1, Gamma=rho (sigma/m) v)")
for name,sig,r in (("L* galaxy @10 kpc",150,10),("dwarf @3 kpc",30,3)):
    rho=(sig*1e3)**2/(2*math.pi*G*(r*KPC)**2); v=math.sqrt(2)*sig*1e3
    need=1/(rho*v*10*GYR)   # m^2/kg
    P("   %-18s rho=%.2e kg/m^3  need sigma/m >= %.2e m^2/kg = %.2f cm^2/g"%(name,rho,need,need*10))
P("   cluster limits (Bullet Cluster etc., LITERATURE, recalled): sigma/m < ~0.5-1 cm^2/g at v~1000 km/s")
# ---- 3. free streaming ----
P("\n[3] Free streaming of a light DM particle (cold requirement)")
a_eq=1/3400; fac=2*(a_eq**-0.5-1)
dfs=lambda beta: beta*(C/(H0*math.sqrt(Om)))*fac/MPC    # comoving Mpc, beta = v_today/c if it had that speed since eq
P("   comoving free-streaming length = %.2e Mpc x (v0/c)"%dfs(1.0))
P("   to keep it below 0.1 Mpc need v0 < %.1f m/s (today-equivalent)"%(0.1/dfs(1.0)*C))
T=1.7e-4; P("   a thermal relic (T~1.9 K => 1.7e-4 eV), m=1 eV has v0/c~3T/m=%.1e -> lambda_fs ~ %.0f Mpc (hot DM, ruled out)"%(3*T,dfs(3*T)))
P("   => a 1-10 eV condensate must be made cold/coherent (axion-like), not thermal: one more hidden requirement")
# ---- 4. frozen flow = component with sound speed c_s ----
P("\n[4] Frozen flow / any pressureless fluid with sound speed c_s: Jeans comoving k_J = sqrt(1.5) a H /c_s")
def aH(z):  # comoving 1/Mpc, flat LCDM + radiation
    a=1/(1+z); Hz=H0*math.sqrt(Om*a**-3+9.1e-5*a**-4+(1-Om)); return a*Hz/C*MPC
for z,k,lab in ((3400,0.2,"CMB-peak scale 0.2/Mpc at equality"),(3,10*0.674,"Lyman-alpha 10 h/Mpc at z=3"),(1,1.0,"cluster scale 1/Mpc at z=1")):
    cs=math.sqrt(1.5)*aH(z)/k*C
    P("   %-40s need c_s < %.2e m/s (= %.1e c)"%(lab,cs,cs/C))
P("   a medium whose perturbations move at c (c_s=c) has k_J ~ horizon: no structure growth. So frozen flow must have c_s ~ 0 AND P=0: that is already cold dark matter.")
# ---- 5. excess grains ----
P("\n[5] Excess grains")
rho_pl=C**5/(1.0546e-34*G**2)
P("   Planck density %.2e kg/m^3; DM/Planck = %.1e  (one extra grain in 10^%.0f)"%(rho_pl,rho_dm/rho_pl,-math.log10(rho_dm/rho_pl)))
P("   in the flow rule only lumps (energy) source the flow (E150); the medium's own density does not (E190-193: bag pressure has rho+P=0, so a uniform excess acts like Lambda, not dust).")
# ---- 6. defects ----
P("\n[6] Point defects as DM (Kibble, ONE per horizon at formation = upper bound)")
GeV=1.602e-10; Mpl=1.221e19
need=rho_dm*C**2/GeV/ (2891*(2.725/2.725)**0 *1e6*0+1) # placeholder
s0=2891e6   # entropy density per m^3 today
need=(rho_dm*C**2/GeV)/s0   # GeV per unit entropy
P("   needed rho_DM/s = %.2e GeV"%need)
for M in (1e19,1e15,1e11,1e7):
    # n/s = 40 (Tf/Mpl)^3 with Tf ~ M (defect mass ~ formation scale)
    ns=40*(M/Mpl)**3
    P("   M=T_f=%.0e GeV: Kibble rho/s=%.2e GeV -> %s the observed (x%.1e)"%(M,M*ns,"over" if M*ns>need else "under",M*ns/need))
Mx=(need*Mpl**3/40)**0.25
P("   M=T_f that gives exactly the observed amount: %.1e GeV (~%.0f orders below Planck mass); Planck-mass defects need dilution of 10^%.0f"%(Mx,math.log10(Mpl/Mx),math.log10(40/(need/Mpl))))
