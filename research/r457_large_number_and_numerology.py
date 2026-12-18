"""r457 (E453): Weinberg/Dirac large-number relations and look-elsewhere for 1/alpha_G=53.0.  numpy only."""
import math, numpy as np
H0=67.4*1e3/3.0857e22; tP=5.391e-44; MPL=1.2209e19
x=H0*tP; print("H0 t_P = %.3e"%x)
tg={"m_nu~0.05eV":5e-11,"m_e":5.11e-4,"m_pi":0.1396,"m_p":0.938,"Lambda_QCD":0.33,"v_EW":246.,"m_t":172.5,"rho_L^1/4 (2.3 meV)":2.3e-12}
for p in [1/2,1/3,1/4,1/6]:
    m=MPL*x**p; print(" p=%.3f  M_Pl*(H0 tP)^p = %.3e GeV  | nearest: "%(p,m)+", ".join("%s x%.1f"%(k,v/m if v>m else m/v) for k,v in tg.items() if 1/10<v/m<10))
print(" Weinberg: m_W=%.3e GeV, m_pi/m_W=%.2f, m_p/m_W=%.2f ; in m^3: %.1f , %.1f"%(MPL*x**(1/3),0.1396/(MPL*x**(1/3)),0.938/(MPL*x**(1/3)),(0.1396/(MPL*x**(1/3)))**3,(0.938/(MPL*x**(1/3)))**3))
# epoch dependence: the relation needs H(t)tP; m fixed. ratio today vs recombination (z=1100, H~ 1.4e4*... ) 
Hrec=H0*math.sqrt(0.315*1101**3); print(" at recombination H is %.1e x larger -> m_W up %.1fx (m_p fixed): relation holds only near today"%(Hrec/H0,(Hrec/H0)**(1/3)))
# look-elsewhere: random log-uniform 'universe age' over 10 decades, how often does a 1/3-power Weinberg mass land within x2.3 of m_pi or m_p?
rng=np.random.default_rng(1); xs=10**rng.uniform(-62,-52,200000)  # 10 decades
hit=0
for xx in xs:
    for p in (1/2,1/3,1/4):
        m=MPL*xx**p
        if any(max(m,v)/min(m,v)<2.3 for v in (0.1396,0.938,5.11e-4,246.,0.05e-9)): hit+=1;break
print(" chance a random epoch gives some p in {1/2,1/3,1/4} within x2.3 of one of 5 particle scales: %.2f -> evidence ~%.1f bits"%(hit/len(xs),-math.log2(max(hit/len(xs),1e-9))))
print("\n== look-elsewhere for 1/alpha_G = 53.02 ==")
vals=[]
from fractions import Fraction
for q in range(1,13):
    for p in range(1,25):
        if math.gcd(p,q)!=1: continue
        for e in (-1,0,1,2):
            vals.append((p/q*math.pi**e,"%d/%d pi^%d"%(p,q,e)))
for e in (0,1,2):  # also with 4pi^2 etc covered; add e,sqrt
    pass
v=np.array([a for a,_ in vals]); inr=v[(v>10)&(v<200)]
print(" candidates in [10,200]: %d"%len(inr))
for lab,rel in [("m_p x2",0.021),("m_p x10",0.069),("m_p x1e3",0.207)]:
    hits=[n for a,n in vals if abs(a/53.02-1)<rel]
    exp=len(inr)*(2*rel)/math.log(200/10)
    print("  window +-%.1f%% (%s): hits=%d expected by chance=%.1f -> %s"%(100*rel,lab,len(hits),exp,hits[:6]))
