"""E520/r527: (A) anomaly bookkeeping for a left-only gauge coupling; (B) does causal order alone know left from right?"""
from fractions import Fraction as F
import numpy as np
# (A) one SM generation as left-handed Weyl fields: (dim_colour, dim_SU2, Y)
def gen(Nc,YQ=None):
    YQ=F(1,2*Nc) if YQ is None else YQ
    Yu=YQ+F(1,2); Yd=YQ-F(1,2)          # right quarks, from Yukawa with Higgs Y=1/2
    YL=-F(1,2); Ye=-1                   # leptons (Nc-independent choice)
    # left-handed fields: Q, u^c, d^c, L, e^c
    return [(Nc,2,YQ),(Nc,1,-Yu),(Nc,1,-Yd),(1,2,YL),(1,1,-Ye)]
def anomalies(fields):
    Y3=sum(c*d*y**3 for c,d,y in fields); Y1=sum(c*d*y for c,d,y in fields)
    SU2Y=sum(c*y*(1 if d==2 else 0) for c,d,y in fields)      # SU(2)^2 Y (index 1/2 dropped)
    SU3Y=sum(d*y*(1 if c>1 else 0) for c,d,y in fields)       # SU(3)^2 Y
    dbl=sum(c for c,d,y in fields if d==2)                    # number of SU(2) doublets (Witten)
    return Y3,Y1,SU2Y,SU3Y,dbl
print("(A) SM generation, Y3 / grav Y / SU2^2 Y / SU3^2 Y / doublets (Witten needs even)")
for Nc in (1,3,5):
    print(f"  Nc={Nc}:",[str(a) for a in anomalies(gen(Nc))])
print("  Nc=3, drop right-handed e^c (left-only content not completed):",[str(a) for a in anomalies(gen(3)[:4])])
print("  Nc=3, drop the lepton doublet:",[str(a) for a in anomalies([f for i,f in enumerate(gen(3)) if i!=3])])
print("  Nc=3, wrong Y_Q=1/3:",[str(a) for a in anomalies(gen(3,F(1,3)))])
# 2D chiral edge model: 3-4-5-0, left charges (3,4) right (5,0)
print("  2D edge 3-4-5-0: sum qL^2 - sum qR^2 =",3**2+4**2-5**2-0**2,"(0 = consistent single-wall gauge theory)")
print("  2D edge single doublet q=1 left only: sum =",1,"(anomalous: needs bulk inflow or partner wall)")
# (B) causal set + reflection
rng=np.random.default_rng(1)
def sprinkle(n):
    pts=[]
    while len(pts)<n:
        p=rng.uniform(-1,1,4)
        if abs(p[0])+np.linalg.norm(p[1:])<1: pts.append(p)
    return np.array(pts)
P=sprinkle(400)
def causal(P):
    dt=P[None,:,0]-P[:,None,0]; dx=np.linalg.norm(P[None,:,1:]-P[:,None,1:],axis=2)
    return (dt>dx)
C=causal(P)
R=P.copy(); R[:,1]*=-1                       # mirror image
print(f"(B) causal set, 400 points in 3+1: relations {C.sum()}; reflected copy identical? {np.array_equal(C,causal(R))}")
# also an orientation-dependent invariant exists in the points but not in C: signed volume of random spatial triples
tri=rng.integers(0,400,(2000,3)); v=lambda Q: np.sign(np.einsum('ij,ij->i',np.cross(Q[tri[:,0],1:]-Q[tri[:,2],1:],Q[tri[:,1],1:]-Q[tri[:,2],1:]),np.ones((2000,3))*0+np.array([0,0,0])+np.array([1,1,1])))
def handed(Q): # triple product of three spatial difference vectors from 4 points
    a,b,c,d=(Q[rng2.integers(0,400,3000),1:] for _ in range(4))
    return np.sign(np.einsum('ij,ij->i',np.cross(b-a,c-a),d-a))
rng2=np.random.default_rng(5); h1=handed(P); rng2=np.random.default_rng(5); h2=handed(R)
print("    spatial handedness of point 4-tuples flips under mirror in",int((h1==-h2).sum()),"of 3000 (so the points know it), causal order is blind to it")
