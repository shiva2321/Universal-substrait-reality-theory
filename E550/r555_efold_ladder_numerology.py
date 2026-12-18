# r555: all the "big log numbers" of the board on one ladder + numerology guard (E336 rule: >10 bits look, >25 bits claim)
import numpy as np, itertools, math
rng=np.random.default_rng(555)
MPl=1.2209e19; me=0.51100e-3; mmu=0.105658; mtau=1.77693; mp=0.938272
H0=67.4*1e3/3.0857e22; c=2.998e8; lP=1.616e-35
N=c/H0/lP
items={'ln(L_Hubble/l_P)':math.log(N),'ln(M_Pl/m_e)':math.log(MPl/me),'ln(M_Pl/m_p)':math.log(MPl/mp),
       '1/alpha_grain needed (E450)':53.02}
print("ladder"); [print(f"  {k:32s} {v:8.3f}") for k,v in items.items()]
print("  ln(M_Pl/m_mu)=%.3f ln(M_Pl/m_tau)=%.3f  (gaps %.4f, %.4f)"%(math.log(MPl/mmu),math.log(MPl/mtau),math.log(mmu/me*0+MPl/me)-math.log(MPl/mmu),math.log(MPl/mmu)-math.log(MPl/mtau)))
print("  Lambda size 1/N^2 = %.2e (obs ~2.8e-122)"%(1/N**2))
vals=list(items.values())
def hits(v,tol=0.03,qmax=4):
    h=[]
    for i,j in itertools.permutations(range(len(v)),2):
        if i>j: continue
        r=v[i]/v[j]
        for p in range(1,qmax+1):
            for q in range(1,qmax+1):
                if math.gcd(p,q)!=1 or (p==q): continue
                if abs(r/(p/q)-1)<tol or abs(1/r/(p/q)-1)<tol: h.append((i,j,p,q,abs(r/(p/q)-1)))
    return h
h=hits(vals); names=list(items)
print("observed simple-ratio hits (p,q<=4, 3%):",len(h))
for i,j,p,q,e in h: print("   ",names[i],"/",names[j],"~",f"{p}/{q} ({100*e:.1f}%)")
# also near-equalities (ratio 1 within 3%)
eq=[(names[i],names[j],vals[i]/vals[j]) for i,j in itertools.combinations(range(4),2) if abs(vals[i]/vals[j]-1)<0.04]
print("near-equal pairs (4%):",eq)
# null: same count of numbers log-uniform in [40,145]
T=200000; cnt=0; cnteq=0
for _ in range(T):
    v=list(np.exp(rng.uniform(np.log(40),np.log(145),4)))
    if len(hits(v))>=len(h): cnt+=1
    if any(abs(v[i]/v[j]-1)<0.04 for i,j in itertools.combinations(range(4),2)): cnteq+=1
print(f"P(null has >= {len(h)} simple-ratio hits) = {cnt/T:.3f}  -> {-math.log2(max(cnt/T,1e-9)):.2f} bits")
print(f"P(null has a near-equal pair within 4%) = {cnteq/T:.3f} -> {-math.log2(cnteq/T):.2f} bits")
print("verdict: the 51.4 vs 53.0 'match' is a ~%.0f%%-likely accident among 4 logs; not a clue."%(100*cnteq/T))
