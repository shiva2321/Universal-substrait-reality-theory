# E510/r515: can integer layer counts on one edge-mode stack give e,mu,tau?
import numpy as np, fractions
rng=np.random.default_rng(1)
me,mm,mt=0.51099895,105.6583755,1776.93; dmt=0.09
d1=np.log(mm/me); d2=np.log(mt/mm)          # 5.3316, 2.8224
s2=dmt/mt                                   # tau error dominates
R=d1/d2; sR=R*s2/d2*1.0                      # error on ratio (tau only)
print("diffs",d1,d2,"ratio",R,"+-",sR)
def best(R,sR,N):
    """smallest a+b<=N integer pair with |a/b-R|<=3 sR ; returns list"""
    return [(a,b) for b in range(1,N) for a in range(1,N) if a+b<=N and abs(a/b-R)<=3*sR]
for N in (20,40,100,200):
    print("N",N,"fits within 3sigma:",best(R,sR,N)[:4])
# null: random ratios in same range, how often a 3-sigma integer fit exists with a+b<=N
for N in (20,40,100):
    hits=0;T=4000
    for _ in range(T):
        r=rng.uniform(1.0,4.0); hits+=bool(best(r,sR*r/R,N))
    print("null N",N,"frac of random ratios fitted:",hits/T)
# physical edge-mode chain: m=exp(-L/xi) from Kitaev chain E0 vs L (exact diag check of xi)
def kit(L,mu=0.0,t=1.0,D=1.0):
    h=np.zeros((2*L,2*L))
    for i in range(L):
        h[i,i]=-mu;h[L+i,L+i]=mu
        if i+1<L:
            h[i,i+1]=h[i+1,i]=-t; h[L+i,L+i+1]=h[L+i+1,L+i]=t
            h[i,L+i+1]=D;h[L+i+1,i]=D;h[i+1,L+i]=-D;h[L+i,i+1]=-D
    return np.abs(np.linalg.eigvalsh(h)).min()
for mu in (1.0,1.5):
    Ls=[8,12,16,20];E=[kit(L,mu) for L in Ls]
    print("mu",mu,"xi",-(Ls[-1]-Ls[0])/np.log(E[-1]/E[0]),"E",E)
# Koide as function of the two ratios, check consistency with integer pair a,b with scale x0
for a,b in [(17,9)]:
    xi=d1/a
    print("17:9 step",xi,"d2 pred",b*xi,"miss",b*xi-d2,"sigma",(b*xi-d2)/(s2))
