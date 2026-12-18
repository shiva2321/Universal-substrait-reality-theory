import numpy as np
c=2.998e8; hbar=1.0546e-34; G=6.674e-11; lP=np.sqrt(hbar*G/c**3); tP=lP/c
H0=67.4e3/3.0857e22; Om=0.315
print("--- Idea 2: rate per Planck tick")
RH=c/H0; A=4*np.pi*RH**2; print(f"A_H/lP^2 = {A/lP**2:.3e}  (grains per Planck tick if grain=lP^3);  S_H=A/4lP^2={A/4/lP**2:.3e} nats -> ratio 4, identity V_dot=A c")
print("per grain per tick:", 3*H0*tP, " ; 1/sqrt(N4) with N4=(RH/lP)^4:", (lP/RH)**2, " rho_L/rho_P:", 5.36e-10/(c**7/(hbar*G**2)))
rhoL=0.685*3*H0**2*c**2/(8*np.pi*G)
print(f"rho_L={rhoL:.3e} J/m^3 ; l_L=(hbar c/rho)^(1/4)={(hbar*c/rhoL)**0.25*1e6:.1f} um")
print("--- Idea 3: a0(z) = c H(z)/2pi vs const")
a0=c*H0/(2*np.pi); print(f"c H0/2pi = {a0:.3e}")
for z in (0.5,1,2,2.3):
    E=np.sqrt(Om*(1+z)**3+1-Om); print(f"z={z}: E={E:.2f}; a0(z)={a0*E:.2e}; BTFR M_b(v) shift = {-np.log10(E):+.2f} dex  (a0~H); 0 for const a0")
print("--- Idea 1: electron")
mp_me=1836.15; print("ln(m_p/m_e)=",np.log(mp_me))
print("ln(m_e/v_EW)=",np.log(0.511e-3/246), " ln(m_e/M_Pl)=",np.log(0.511e6/1.221e28))
# k_mu bound: Δmu/mu = k * Δ(phi/c^2); WD: phi~1e4*phi_Earth, phi_Earth/c^2=6.96e-10
phiE=6.96e-10
for name,dm,err,ph in (("GD133",-2.7e-5,4.7e-5,1e4),("G29-38",-5.8e-5,3.8e-5,2e4)):
    print(f"{name}: k = {dm/(ph*phiE):.1f} +- {err/(ph*phiE):.1f}")
print("so |k|<~10-15 (2 sigma). Medium: k = (d/xi)*eps, eps = response of d/xi to potential (free).  d/xi=7.5 -> |eps|<~1.5-2;  13 -> <~1; 51.5 -> <~0.3")
print("--- Koide for neutrinos with measured splittings")
def Q(m): return m.sum()/(np.sqrt(m).sum())**2
d21=7.5e-5; d31=2.51e-3
ms=np.logspace(-6,0,2000); q=[]
for m1 in ms: q.append(Q(np.array([m1,np.sqrt(m1**2+d21),np.sqrt(m1**2+d31)])))
q=np.array(q); print(f"NO: Q range {q.min():.3f}..{q.max():.3f} (max at m1->0: {q[0]:.3f}); Q=2/3 reachable: {q.max()>=2/3}")
q=[]
for m3 in ms:
    m2=np.sqrt(m3**2+2.49e-3); m1=np.sqrt(m2**2-d21) if m2**2>d21 else 0
    q.append(Q(np.array([m1,m2,m3])))
q=np.array(q); print(f"IO: Q range {q.min():.3f}..{q.max():.3f}; reachable: {q.max()>=2/3}")
# what if sqrt(m) Koide-type with u^2=2 on sqrt masses as circulant: needs Q=2/3 -> impossible, but Q^-1 version? report mass-ratio needed
print("--- Idea 4: Maxwell count z=2D: D=3 <-> z=6 (input); fraction z/2D for D=4:",6/8)
