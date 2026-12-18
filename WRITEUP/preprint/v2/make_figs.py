"""Figures and worked numbers for the preprint v2. Run: python3 make_figs.py
Inputs are either standard constants or numbers copied from our notes (cited in each caption)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,"figure.dpi":150,"font.family":"DejaVu Sans"})
C1,C2,C3,C4="#1b6ca8","#d1495b","#2a9d8f","#6b6b6b"
out=open("numbers.txt","w")
def say(*a):
    print(*a); print(*a,file=out)

# ---------- F1: river model of Schwarzschild ----------
G=6.674e-11; c=2.998e8; Msun=1.989e30
rs=2*G*Msun/c**2
say("Sun: Schwarzschild radius rs = %.3f km"%(rs/1e3))
r=np.linspace(0.3,6,500)   # units of rs
v=np.sqrt(1/r)             # v/c = sqrt(rs/r)
fig,ax=plt.subplots(1,2,figsize=(9,3.4))
ax[0].plot(r,v,C1,lw=2,label="flow speed  v/c = √(rs/r)")
ax[0].axhline(1,color=C4,ls="--",lw=1); ax[0].text(4.2,1.03,"speed of light",color=C4,fontsize=8)
ax[0].axvline(1,color=C2,ls=":",lw=1.5); ax[0].text(1.05,0.15,"horizon\nr = rs",color=C2,fontsize=8)
ax[0].set_xlabel("distance r  (in units of rs)"); ax[0].set_ylabel("v / c"); ax[0].set_ylim(0,1.8); ax[0].legend(frameon=False,fontsize=8,loc="upper right")
ax[0].set_title("Space 'streams' inward")
rr=np.linspace(0.3,6,500); vv=np.sqrt(1/rr)
ax[1].plot(rr,1-vv,C3,lw=2,label="outgoing light, c − v"); ax[1].plot(rr,-(1+vv),C1,lw=2,label="ingoing light, −(c + v)")
ax[1].axhline(0,color=C4,lw=.8); ax[1].axvline(1,color=C2,ls=":",lw=1.5)
ax[1].set_xlabel("distance r  (in units of rs)"); ax[1].set_ylabel("light speed seen from far away (units of c)")
ax[1].legend(frameon=False,fontsize=8,loc="lower right"); ax[1].set_title("Outgoing light is held at the horizon")
plt.tight_layout(); plt.savefig("figs/f1_river.png"); plt.close()

# Unruh and Hawking numbers
hbar=1.0546e-34; kB=1.3807e-23
Tu=hbar*9.81/(2*np.pi*c*kB); say("Unruh temperature for a=9.81 m/s^2: %.2e K"%Tu)
kappa=c**4/(4*G*Msun)   # surface gravity of horizon = c^4/(4GM)
Th=hbar*kappa/(2*np.pi*c*kB); say("Hawking T for 1 solar mass: %.2e K"%Th)

# ---------- F2: isotropy (E52) ----------
cuts=["(100)","(110)","(111)"]; eta=np.array([0.02418,0.02798,0.03068]); Gn=1/(4*eta)
say("Induced G proportional to 1/eta: ",[round(x,2) for x in Gn], " spread (max-min)/max = %.1f%%"%(100*(Gn.max()-Gn.min())/Gn.max()))
fig,ax=plt.subplots(1,2,figsize=(8,3.2))
ax[0].bar(cuts,eta/eta[0],color=[C3,C1,C1]); ax[0].axhline(1,color=C4,lw=.8)
for i,x in enumerate(eta/eta[0]): ax[0].text(i,x+0.01,"%.3f"%x,ha="center",fontsize=9)
ax[0].set_ylim(0.9,1.35); ax[0].set_ylabel("entropy per area, relative to (100)"); ax[0].set_title("Cubic lattice: cut direction matters")
Gr=Gn/Gn[0]
ax[1].bar(cuts,Gr,color=[C3,C2,C2]); ax[1].axhline(1,color=C4,lw=.8)
for i,x in enumerate(Gr): ax[1].text(i,x+0.01,"%.2f"%x,ha="center",fontsize=9)
ax[1].set_ylim(0.6,1.1); ax[1].set_ylabel("implied G, relative to (100)"); ax[1].set_title("Implied G depends on direction")
plt.tight_layout(); plt.savefig("figs/f2_isotropy.png"); plt.close()

# ---------- F3: Koide ----------
me,mmu,mtau=0.51099895,105.6583755,1776.86
def Q(m): m=np.asarray(m,float); return m.sum(-1)/np.sqrt(m).sum(-1)**2
q=Q([me,mmu,mtau]); say("Koide Q (PDG masses) = %.7f ; 2/3 = %.7f ; difference = %.2e"%(q,2/3,q-2/3))
dq_tau=1.2e-1  # PDG uncertainty on m_tau in MeV (0.12)
# propagate m_tau uncertainty
q_hi=Q([me,mmu,mtau+0.12]); q_lo=Q([me,mmu,mtau-0.12]); say("Q range from m_tau +-0.12 MeV: %.7f .. %.7f"%(q_lo,q_hi))
rng=np.random.default_rng(1); N=2_000_000
lo,hi=np.log(me),np.log(mtau)
lm=np.sort(rng.uniform(lo,hi,(N,3)),axis=1); Qr=Q(np.exp(lm))
frac=np.mean(np.abs(Qr-2/3)<abs(q-2/3)+1.5e-5*2/3*0)  # within observed distance
for w in (1e-2,1e-3,1e-4):
    say("random log-uniform triples (me..mtau) with |Q-2/3|<%g : %.2e"%(w,np.mean(np.abs(Qr-2/3)<w)))
say("fraction within the observed distance %.1e of 2/3 : %.2e"%(abs(q-2/3),np.mean(np.abs(Qr-2/3)<abs(q-2/3))))
fig,ax=plt.subplots(1,2,figsize=(9,3.3))
ax[0].hist(Qr,bins=80,color="#c9d6e2",density=True)
for val,lab,col in [(2/3,"charged leptons\nQ = 0.666661",C2)]: ax[0].axvline(val,color=col,lw=2); ax[0].text(val+0.01,3.0,lab,color=col,ha="left",fontsize=8)
ax[0].set_xlabel("Q = (m1+m2+m3) / (√m1+√m2+√m3)²"); ax[0].set_ylabel("density"); ax[0].set_title("Random triples (log-uniform, e to tau range)")
ax[0].set_xlim(0.33,1.0)
names=["neutrinos\n(best case)","down\nquarks","up\nquarks","charged\nleptons"]; vals=[0.585,0.743,0.887,q]
cols=[C4,C4,C4,C2]
ax[1].barh(names,vals,color=cols); ax[1].axvline(2/3,color=C2,ls="--",lw=1); ax[1].set_xlim(0.3,1)
ax[1].set_xlabel("Q"); ax[1].set_title("Only charged leptons sit on 2/3"); 
ax[1].text(0.585-0.01,0,"max 0.585",ha="right",va="center",fontsize=8,color="w")
plt.tight_layout(); plt.savefig("figs/f3_koide.png"); plt.close()

# ---------- F4: UHE photon test (E141 tables) ----------
E=np.array([6e18,1e19,2e19,4e19,8e19]); B=np.array([250,53,11,3.7,1.9])
Eo=np.array([6e18,1e19,2e19]); eta_on=np.array([8.6e-3,1.9e-3,2.3e-4])
fig,ax=plt.subplots(1,2,figsize=(9,3.4))
ax[0].loglog(Eo,eta_on,"o-",color=C1,lw=2,label="smallest |η| that makes the sky transparent")
ax[0].axhline(0.67,color=C2,ls="--"); ax[0].text(6.3e18,0.75,"grain size from Jacobson's G: |η| = 0.67",color=C2,fontsize=8)
ax[0].axhline(0.0149,color=C3,ls="--"); ax[0].text(6.3e18,0.0165,"Auger bound (alt. scenario): 0.0149",color=C3,fontsize=8)
ax[0].set_xlabel("photon energy (eV)"); ax[0].set_ylabel("|η|"); ax[0].set_title("Photon slowdown needed vs. what A has"); ax[0].legend(frameon=False,fontsize=8,loc="lower left")
kap=np.array([1e-7,1e-6,1e-5,1e-4]); Bk=np.array([64,46,0.33,1e-10])
ax[1].loglog(kap,Bk,"s-",color=C1,lw=2); ax[1].axhline(1,color=C4,ls="--",lw=1); ax[1].text(1.2e-7,1.4,"B = 1: no extra photons",fontsize=8,color=C4)
ax[1].axvline(6e-6,color=C2,ls=":"); ax[1].text(7e-6,1e-6,"κ ≈ 6×10⁻⁶",color=C2,fontsize=8)
ax[1].axvspan(0.03,0.3,color=C3,alpha=.25) if False else None
ax[1].text(2e-7,1e-8,"natural size of κ for a proton\nis 0.03 to 0.3, far to the right",fontsize=8,color="#1d6b62")
ax[1].set_xlabel("κ = share of the photon's grain effect that protons inherit"); ax[1].set_ylabel("B at 10 EeV (photon flux, A / Einstein)"); ax[1].set_title("Photon brightening switches off (toy)")
plt.tight_layout(); plt.savefig("figs/f4_uhe.png"); plt.close()

# ---------- F5: exclusion map ----------
fp=np.logspace(-3,0,300); ph=np.logspace(-5,-1.5,300); FP,PH=np.meshgrid(fp,ph)
fig,ax=plt.subplots(figsize=(5.6,4))
for thr,lab,ls in [(3e-4,"excluded today",'-'),(1e-4,"if limit improves ×3",'--'),(3e-5,"if limit improves ×10",':')]:
    ax.contour(FP,PH,FP*PH,levels=[thr],colors=[C2],linestyles=ls,linewidths=1.6)
    ax.text(0.7e-3 if thr==3e-4 else 1.5e-3,thr/1.5e-3*1.0 if False else thr/0.002*1.0,"",fontsize=7)
ax.set_xscale("log"); ax.set_yscale("log")
ax.text(0.3,0.016,"A excluded\n(above the solid line)",color=C2,fontsize=9,ha="center")
ax.text(0.0016,3.0e-5*0.7,"A alive",color=C3,fontsize=9)
for x,y in [(0.13,1e-3),(0.31,1e-3),(0.31,1e-4),(0.05,1e-3)]:
    ax.plot(x,y,"o",color=C1)
ax.text(0.34,1.15e-3,"0.31, 10⁻³",fontsize=7); ax.text(0.34,0.55e-4,"0.31, 10⁻⁴",fontsize=7); ax.text(0.14,0.7e-3,"0.13",fontsize=7); ax.text(0.052,1.15e-3,"0.05",fontsize=7)
ax.set_xlabel("proton fraction above ~10^19.5 eV, f_p"); ax.set_ylabel("photon fraction for pure protons, φ₁")
ax.set_title("Solid: f_p × φ₁ = 3×10⁻⁴ (today).\nDashed: limit ×3 better. Dotted: ×10.",fontsize=9)
ax.set_xlim(1e-3,1); ax.set_ylim(1e-5,10**-1.5)
plt.tight_layout(); plt.savefig("figs/f5_exclusion.png"); plt.close()

# ---------- F6: neutrino sums ----------
d21=7.49e-5; d31=2.513e-3; d32i=2.484e-3
m=np.logspace(-4,0,400)
no=m+np.sqrt(m**2+d21)+np.sqrt(m**2+d31)
io=m+np.sqrt(m**2+d32i)+np.sqrt(m**2+d32i+d21)
say("min sum NO = %.4f eV, IO = %.4f eV"%(no[0],io[0]))
fig,ax=plt.subplots(figsize=(6.2,3.8))
ax.loglog(m,no,C1,lw=2,label="normal ordering"); ax.loglog(m,io,C3,lw=2,label="inverted ordering")
ax.axhline(0.064,color=C2,ls="--"); ax.text(1.2e-4,0.0675,"DESI+CMB, ΛCDM: < 0.064 eV",color=C2,fontsize=8)
ax.axhline(0.16,color=C2,ls=":"); ax.text(1.2e-4,0.17,"with evolving dark energy: < 0.16 eV",color=C2,fontsize=8)
ax.plot(0.0114,0.077,"o",color=C1); ax.annotate("even-ring edge, normal:\nsum ≥ 0.077 eV",(0.0114,0.077),(0.0025,0.30),fontsize=8,arrowprops=dict(arrowstyle="-",color=C4))
ax.plot(2.9e-6,0.099,"o",color=C3); ax.annotate("even ring, inverted:\nsum ≈ 0.099 eV",(2.9e-6,0.099),(2e-6,0.30),fontsize=8,arrowprops=dict(arrowstyle="-",color=C4))
ax.set_xlabel("lightest neutrino mass (eV)"); ax.set_ylabel("sum of masses (eV)"); ax.set_ylim(0.03,1.2); ax.legend(frameon=False,loc="lower right")
plt.tight_layout(); plt.savefig("figs/f6_neutrinos.png"); plt.close()

# ---------- F7: numerology price (E336) ----------
tg=["1/α","m_p/m_e","sin²θ_W","α_s","1/α at grain"]; lam=np.array([2.3e-4,1.3e-5,415,1.7e4,3.4e4]); bits=-np.log2(lam)
say("bits of evidence for a hit at the error level:",dict(zip(tg,np.round(bits,1))))
fig,ax=plt.subplots(figsize=(5.6,3.2))
ax.bar(tg,bits,color=[C3,C3,C4,C4,C4]); ax.axhline(0,color="k",lw=.8); ax.axhline(25,color=C2,ls="--"); ax.text(4.4,26,"claim above ~25 bits",color=C2,ha="right",fontsize=8)
ax.axhline(10,color="#e9a03b",ls="--"); ax.text(4.4,11,"worth a look above ~10 bits",color="#b46d00",ha="right",fontsize=8)
ax.set_ylabel("evidence from a perfect hit (bits)"); ax.set_title("Even a perfect match is worth little")
plt.setp(ax.get_xticklabels(),fontsize=8)
plt.tight_layout(); plt.savefig("figs/f7_numerology.png"); plt.close()

# ---------- worked numbers: G and Lambda ----------
mp=0.938272; MPl=1.220890e19
aG=(mp/MPl)**2; say("alpha_G=(m_p/M_Pl)^2 = %.3e ; 1/alpha_G = %.3e"%(aG,1/aG))
lP=1.616255e-35; t0=13.8e9*3.156e7; ct=c*t0; Lam=1.089e-52
say("c*t0 = %.3e m ; ct0/lP = %.3e"%(ct,ct/lP))
say("Lambda*lP^2 = %.3e ; 1/(ct0/lP)^2 = %.3e ; ratio = %.2f"%(Lam*lP**2,(lP/ct)**2,Lam*lP**2/(lP/ct)**2))
N=(ct/lP)**4; say("if V ~ (ct0)^4 : 1/sqrt(N) = %.3e (vs Lambda lP^2 = %.3e)"%(1/np.sqrt(N),Lam*lP**2))
