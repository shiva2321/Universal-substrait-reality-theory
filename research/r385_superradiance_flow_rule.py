"""r385: superradiant amplification on a draining, rotating flow (2+1 D, c=1, lapse 1).
Compares (a) lab-style conserved 2D drain  u=1/r, Omega=Oh/r^2
         (b) flow-rule vacuum shape (Kepler river, frame dragging) u=r^-1/2, Omega=Oh/r^3
Wave equation (kinematics only): (d_t + div v)(d_t + v.grad)Phi - lap Phi = 0.
Horizon radius r_h = 1 (u(r_h)=1). Flows are smoothly switched off between R1 and R2 so far field is free Bessel.
Gain Z = |alpha/beta|^2 - 1 (outgoing/ingoing at infinity).  Run: python3 r385_superradiance_flow_rule.py
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import hankel1, hankel2, h1vp, h2vp
R1, R2 = 40.0, 80.0
def cut(r):
    if r<=R1: return 1.0
    if r>=R2: return 0.0
    x=(r-R1)/(R2-R1); return 1-(3*x**2-2*x**3)
def prof(kind,Oh):
    if kind=='lab':
        u=lambda r:cut(r)/r; Om=lambda r:cut(r)*Oh/r**2
    else:
        u=lambda r:cut(r)/np.sqrt(r); Om=lambda r:cut(r)*Oh/r**3
    return u,Om
def gain(kind,Oh,w,m):
    u,Om=prof(kind,Oh); h=1e-6
    du=lambda r:(u(r+h)-u(r-h))/(2*h)
    # D = -i w + vr d_r + i m Om ; vr=-u. equation: (-iw + (1/r) d_r(r vr .) + i m Om) D R - (1/r)(r R')' + m^2 R/r^2=0
    # write: vr^2 R'' form. Let a=-iw+i m Om. D R = vr R' + a R.
    # (1/r)(r vr X)' = vr X' + (vr/r + vr') X  with X = D R
    def rhs(r,y):
        R,Rp=y; vr=-u(r); vrp=-du(r); a=-1j*w+1j*m*Om(r)
        ap=(1j*m*(Om(r+h)-Om(r-h))/(2*h))
        b=vr/r+vrp
        # X = vr Rp + a R ; X' = vr Rpp + vrp Rp + a Rp + ap R
        # eq: vr X' + (b + a) X - Rpp - Rp/r + m^2 R/r^2 = 0
        X=vr*Rp+a*R
        # collect Rpp: vr^2 - 1
        rest=vr*(vrp*Rp+a*Rp+ap*R)+(b+a)*X-Rp/r+m*m*R/r**2
        Rpp=-rest/(vr**2-1)
        return [Rp,Rpp]
    # horizon regularity: at vr^2=1 coefficient of Rpp vanishes -> rest=0 gives Rp. Start at r_h+eps by Taylor on rest=0.
    rh=1.0; e=1e-4; r0=rh+e
    vr=-u(r0); vrp=-du(r0); a=-1j*w+1j*m*Om(r0); ap=1j*m*(Om(r0+h)-Om(r0-h))/(2*h); b=vr/r0+vrp
    # rest(Rp,R)=0 linear: Rp*(vr*(vrp+a)+(b+a)*vr-1/r0) + R*(vr*ap+(b+a)*a+m*m/r0**2)=0
    cP=vr*(vrp+a)+(b+a)*vr-1/r0; cR=vr*ap+(b+a)*a+m*m/r0**2
    y0=[1+0j,-cR/cP]
    s=solve_ivp(rhs,[r0,R2],y0,method='DOP853',rtol=1e-10,atol=1e-12)
    R,Rp=s.y[0,-1],s.y[1,-1]
    # match to alpha H1(wr)+beta H2(wr)
    k=w; z=k*R2
    M=np.array([[hankel1(m,z),hankel2(m,z)],[k*h1vp(m,z),k*h2vp(m,z)]],dtype=complex)
    al,be=np.linalg.solve(M,[R,Rp])
    return abs(al/be)**2-1
if __name__=='__main__':
    ws=np.linspace(0.05,1.2,24)
    for kind in ['lab','flow']:
        for Oh in [0.5,1.0,2.0,4.0]:
            best=(-9,0,0)
            for m in [1,2,3]:
                for w in ws:
                    if w>=m*Oh*1.0 and False: continue
                    try: z=gain(kind,Oh,w,m)
                    except Exception as ex: continue
                    if z>best[0]: best=(z,w,m)
            print(f"{kind:5s} Omega_h={Oh:3.1f} (horizon units): max gain {100*best[0]:6.1f}%  at w={best[1]:.2f}, m={best[2]}",flush=True)
