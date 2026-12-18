"""r396: superfluid-DM (phonon) pull vs SPARC. Run: python3 -I r396_... <data_dir> <out_dir>
Models are typed-in forms; a0 is FITTED (one number) or set to c*H0/2pi (zero fit). Nothing else tuned.
Same cuts as r375 (Q<3, inc>=30, point error<10%, Yd=0.5, Yb=0.7)."""
import sys, os, glob, math
import numpy as np
from scipy.optimize import minimize_scalar
data, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
KPC=3.0857e19; C=2.998e8; G=6.674e-11; MSUN=1.989e30; H=6.626e-34; EV=1.602e-19
log=open(os.path.join(out,"r396_results.txt"),"w")
def P(*a):
    s=" ".join(str(x) for x in a); print(s); log.write(s+"\n")
tab={}
for ln in open(os.path.join(data,"SPARC_Lelli2016c.mrt")).read().splitlines()[98:]:
    t=ln.split()
    if len(t)<18: continue
    tab[t[0]]=dict(inc=float(t[5]),Q=int(t[-2]))
rows=[]
for f in sorted(glob.glob(os.path.join(data,"rotmod","*_rotmod.dat"))):
    n=os.path.basename(f).replace("_rotmod.dat","")
    if n not in tab or tab[n]["Q"]>=3 or tab[n]["inc"]<30: continue
    a=np.loadtxt(f,comments="#")
    if a.ndim!=2: continue
    R,V,e,Vg,Vd,Vb=[a[:,i] for i in range(6)]
    gb=(Vg*np.abs(Vg)+0.5*Vd**2+0.7*Vb**2)*1e6/(R*KPC); go=(V*1e3)**2/(R*KPC)
    ok=(e/V<0.10)&(gb>0)&(V>0)
    for i in np.where(ok)[0]: rows.append((n,R[i],go[i],gb[i],V[i]))
names=np.array([r[0] for r in rows]); Rk=np.array([r[1] for r in rows]); go=np.array([r[2] for r in rows]); gb=np.array([r[3] for r in rows]); Vo=np.array([r[4] for r in rows])
P("galaxies/points:",len(set(names)),len(go))
lgo=np.log10(go)
models={
 "RAR (McGaugh 2016)": lambda g,a0: g/(1-np.exp(-np.sqrt(g/a0))),
 "superfluid phonon g_b+sqrt(a0 g_b)": lambda g,a0: g+np.sqrt(a0*g),
 "simple MOND nu": lambda g,a0: 0.5*g+np.sqrt(0.25*g*g+a0*g),
 "deep-MOND only sqrt(a0 g_b) (no Newton term)": lambda g,a0: np.sqrt(a0*g),
}
def rms(f,a0): return np.sqrt(np.mean((lgo-np.log10(f(gb,a0)))**2))
cH2p={}
for H0 in (67.4,73.0): cH2p[H0]=C*H0*1e3/3.0857e22/(2*math.pi)
P("c*H0/2pi: H0=67.4 -> %.3e ; H0=73 -> %.3e"%(cH2p[67.4],cH2p[73.0]))
best={}
for k,f in models.items():
    r=minimize_scalar(lambda x: rms(f,10**x),bounds=(-11.5,-8.5),method="bounded")
    a0=10**r.x; best[k]=a0
    P("%-48s a0_fit=%.3e (a0/(cH0/2pi,67.4)=%.2f) rms=%.3f dex | rms at cH0/2pi(67.4)=%.3f"%(k,a0,a0/cH2p[67.4],r.fun,rms(f,cH2p[67.4])))
# residual trend vs g_bar for the superfluid form and RAR
P("\nmean residual (obs-model, dex) by g_bar bin, at each model's own fitted a0")
bins=[(-13,-11.5),(-11.5,-11),(-11,-10.5),(-10.5,-10),(-10,-9)]
P("%-48s"%"model"+"  "+"  ".join("[%.1f,%.1f)"%b for b in bins))
for k,f in models.items():
    res=lgo-np.log10(f(gb,best[k])); s=[]
    for lo,hi in bins:
        m=(np.log10(gb)>=lo)&(np.log10(gb)<hi); s.append("%+.3f(N%d)"%(res[m].mean(),m.sum()) if m.sum() else "  -  ")
    P("%-48s %s"%(k,"  ".join(s)))
# ---- condensate extent test (isothermal halo, V_flat = V of point): is the point inside the condensate? ----
P("\n=== condensation radius test (BEC if n*lambda^3>2.612, kT=m*sigma^2, isothermal halo rho=sigma^2/(2 pi G r^2)) ===")
def rc_kpc(m_eV,sig_kms):
    m=m_eV*EV/C**2; s=sig_kms*1e3
    # rho*h^3/((2pi)^1.5 m^4 s^3)=2.612 with rho=s^2/(2 pi G r^2)
    r2=(s**2/(2*math.pi*G))*H**3/((2*math.pi)**1.5*m**4*s**3*2.612)
    return math.sqrt(r2)/KPC
for m in (0.1,0.3,0.6,1.0,2.0):
    P("m=%.1f eV: r_c(sigma=20)=%.3g kpc, r_c(60)=%.3g, r_c(150)=%.3g, cluster r_c(sigma=1000)=%.3g kpc"%(m,rc_kpc(m,20),rc_kpc(m,60),rc_kpc(m,150),rc_kpc(m,1000)))
Vflat=np.array([np.median(Vo[names==n][-5:]) for n in names])
for m in (0.6,1.0,2.0,5.0):
    out_frac=np.mean([Rk[i] > rc_kpc(m,Vflat[i]/math.sqrt(2)) for i in range(len(Rk))])
    P("m=%.1f eV: fraction of SPARC points lying OUTSIDE the condensate: %.3f"%(m,out_frac))
