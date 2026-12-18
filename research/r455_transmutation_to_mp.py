"""r455 (E451): how close does a natural grain-scale strong coupling get to m_p/M_Pl?
SM-only 2-loop alpha_s running with quark thresholds; m_p = 2.83*Lambda_MSbar(nf=3) (lattice ratio, a few % uncertain).
Pure arithmetic; no new physics input except the numbers typed below."""
import numpy as np, math
MPL=1.2209e19          # GeV, G^-1/2
MP=0.93827; RATIO=2.83 # m_p/Lambda3
MC,MB,MT=1.27,4.18,172.5; MZ=91.1876
def beta(a,nf):
    b0=11-2*nf/3; b1=102-38*nf/3
    return -(a*a/(2*math.pi))*(b0+b1*a/(4*math.pi))
def run(a,t0,t1,nf,n=4000):
    h=(t1-t0)/n; t=t0
    for _ in range(n):
        k1=beta(a,nf);k2=beta(a+h*k1/2,nf);k3=beta(a+h*k2/2,nf);k4=beta(a+h*k3,nf)
        a+=h*(k1+2*k2+2*k3+k4)/6
    return a
def lam3_from_planck(invag, mt_on=True):
    a=1/invag; t=math.log(MPL)
    segs=[(MT,6),(MB,5),(MC,4)]
    for m,nf in segs:
        a=run(a,t,math.log(m),nf); t=math.log(m)
    a3=a  # alpha at mu=m_c (nf=4 -> 3 matched continuously); Lambda3 from the nf=3 2-loop formula at mu=m_c
    if not(0<a3<2): return None,a3
    b0=9;b1=64; x=a3/(4*math.pi)
    L=MC*math.exp(-1/(2*b0*x))*(b0*x)**(-b1/(2*b0**2))
    return L,a3
def mp_of(invag):
    L,a3=lam3_from_planck(invag)
    return None if L is None else RATIO*L
def alpha_MZ(invag):
    a=1/invag; t=math.log(MPL)
    a=run(a,t,math.log(MT),6); t=math.log(MT); a=run(a,t,math.log(MZ),5); return a
print("test: m_p(50)=",mp_of(50.),"m_p(55)=",mp_of(55.))
# sign-robust bisection
f=lambda x: math.log((mp_of(x) or 1e6)/MP)
lo,hi=48.,56.
assert f(lo)*f(hi)<0,(f(lo),f(hi))
for _ in range(60):
    mid=(lo+hi)/2
    if f(lo)*f(mid)<=0: hi=mid
    else: lo=mid
x0=(lo+hi)/2
print("1/alpha_G needed for m_p exactly = %.3f  (alpha_s(MZ) it implies = %.4f, measured 0.1180)"%(x0,alpha_MZ(x0)))
d=(f(x0+0.05)-f(x0-0.05))/0.1
print("d ln m_p / d(1/alpha_G) = %.3f per unit"%d)
for lab,fac in [("x2",2),("x10",10),("x1e3",1e3),("x1e6",1e6)]:
    dx=math.log(fac)/abs(d); print(" m_p within %-5s -> 1/alpha_G = %.2f +- %.2f  (%.1f%%)"%(lab,x0,dx,100*dx/x0))
print("m_p/M_Pl at x0 = %.3e ; G m_p^2/(hbar c) = %.3e (observed 5.9e-39)"%(MP/MPL,(MP/MPL)**2))
print("\nscan:")
for x in [30,35,40,45,48,50,51,52,52.5,53,54,55,60,70,80,100]:
    m=mp_of(x); print(" 1/aG=%5.1f  m_p=%s GeV  Gm_p^2=%s"%(x,"%.2e"%m if m else "no confinement-ish","%.1e"%((m/MPL)**2) if m else "-"))
# natural candidates
print("\ncandidate natural values and what proton mass they give:")
cands={"16pi":16*math.pi,"17pi":17*math.pi,"4pi^2*4/3":4*math.pi**2*4/3,"50":50.0,"2*8pi/...(8pi^2/3*2)":8*math.pi**2/3*2,
       "4pi*4":16*math.pi,"6pi^2 (=59.2)":6*math.pi**2,"4pi^2 (=39.5)":4*math.pi**2,"3*(4pi)^1.0 (=37.7)":12*math.pi,"137/e^1":137.036/math.e,"N=3: 2pi*N*..(=18.8)":6*math.pi}
for k,v in cands.items():
    m=mp_of(v); print("  %-24s 1/aG=%6.2f  m_p=%s GeV"%(k,v,"%.2e"%m if m else "n/a"))
