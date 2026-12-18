"""r456 (E452): three 'count the grains' routes to G, each reduced to a/l_P.  Pure arithmetic, conventions printed.
1 Sakharov heat-kernel: 1/G = N_eff*L^2/(12 pi)  (proper-time cutoff; scalar xi=0 weight 1, Weyl 1, Dirac 2, gauge vector -2 incl. ghosts)
2 Area law: 1/(4G) = s/a^2 (s nats per cell)  and Frolov-Fursaev check 1/(4G) = N_eff L^2/(48 pi)
3 Everpresent-Lambda amplitude: Lambda*sqrt(V) = 0.72 (E300, Planck units); model Lambda*sqrt(V)=8 pi alpha (l_P/l)^2 (convention recalled from E300 note)"""
import math
print("== route 1: Sakharov, SM content ==")
rows={"SM, Higgs xi=0 (4 real scalars)":4+45-24,"SM, Higgs xi=1/6 (conformal)":0+45-24,"SM + 3 nu_R (48 Weyl)":4+48-24,"SM, Higgs xi=-10":4*(1+60)+45-24,"SM w/o gauge bosons (sign problem ignored)":4+45}
for k,N in rows.items():
    if N<=0: print("  %-46s N_eff=%d -> negative or zero, no induced G"%(k,N)); continue
    a=math.sqrt(N/(12*math.pi)); print("  %-46s N_eff=%3d  a=1/L = %.2f l_P  (L=%.2f M_Pl)"%(k,N,a,1/a))
print("  scheme note: momentum cutoff / lattice change the coefficient by O(1) and can flip signs; so a/l_P = 0.5-2 is the honest band")
print("\n== route 2: area law ==")
for s,lab in [(math.log(2),"1 bit/cell"),(1.0,"1 nat/cell"),(2*math.log(2),"2 bits/cell"),(math.log(3),"1 trit/cell")]:
    a=math.sqrt(4*s); print("  %-12s cell area a^2 = 4 s l_P^2 -> a = %.2f l_P (square cell)"%(lab,a))
N=25; print("  Frolov-Fursaev: per scalar S=A/(48 pi eps^2); N_eff=25 -> eps=%.2f l_P (same as route 1 by construction)"%math.sqrt(N/(12*math.pi)))
print("\n== route 3: Lambda amplitude ==")
for al,lab in [(0.01,"ADGS-fit low"),(0.02,"ADGS-fit high"),(0.0286,"exact match 0.72/8pi"),(0.1,""),(1.0,"'natural' O(1)")]:
    r=math.sqrt(8*math.pi*al/0.72); print("  alpha=%.4f %-22s -> l/l_P = %.2f"%(al,lab,r))
print("\nKEY: if l=l_P is *assumed* the Lambda size match is l-free (l cancels); it constrains l/l_P only via the amplitude alpha, which the model leaves free.")
print("\nSUMMARY: a/l_P from the three routes: 0.8 (Sakharov), 1.7-2 (area law), 0.6-5.9 (Lambda). Window 0.6-6. None gives a in metres independently of G.")
print("\n== what 'G derived' needs ==")
import math
print("dimensionless target G m_p^2/(hbar c) = (m_p a/hbar c)^2 * (l_P/a)^2 :  second factor 0.03-3 (above); first factor = exp(-2*2pi/(b0 alpha_G)) -> r455 (needs 1/alpha_G=53.0+-1.1 for factor 2^2 in G)")
