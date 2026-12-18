"""E460 part b: how big a clock-rate difference does timescape need, how big can GR/LCDM structure make it,
and how big a local-H void would the Hubble tension need (linear theory, CAMB Planck-like)."""
import numpy as np, camb
from scipy.integrate import simpson
c=299792.458; h=0.674
p=camb.CAMBparams(); p.set_cosmology(H0=67.4,ombh2=0.0224,omch2=0.120); p.InitPower.set_params(As=2.1e-9,ns=0.965)
p.set_matter_power(redshifts=[0.],kmax=20); r=camb.get_results(p)
k,zz,pk=r.get_matter_power_spectrum(minkh=1e-5,maxkh=20,npoints=2000); pk=pk[0]  # k in h/Mpc, P in (Mpc/h)^3
Om=(0.0224+0.120)/h**2; f=Om**0.55
def sig(R,kind='top'):  # R in Mpc/h
    x=k*R; W=3*(np.sin(x)-x*np.cos(x))/x**3
    return np.sqrt(simpson(pk*W**2*k**3/(2*np.pi**2),x=np.log(k)))
def phi(R): # rms potential /c^2 from smoothed density: Phi_k = -1.5 Om H0^2 delta_k/k^2 ; sigma_Phi^2 = int P Phi...
    x=k*R; W=3*(np.sin(x)-x*np.cos(x))/x**3
    H0c=100/c  # h/Mpc... H0/c=100h km/s/Mpc / c in h/Mpc units
    return np.sqrt(simpson(pk*W**2*(1.5*Om*H0c**2/k**2)**2*k**3/(2*np.pi**2),x=np.log(k)))
print('R(Mpc/h) sigma_delta  rms Phi/c^2   sigma_H_local/H (=f sigma/3)  needed-void-for-9%  nsigma')
need=0.0949   # (73.49-67.19)/67.19 ... fractional excess
for R in (20,50,100,150,200,300):
    s=sig(R); print('%5d  %.3f   %.2e   %.4f   delta=%.2f  %.1f sigma'%(R,s,phi(R),f*s/3,-3*need/f,3*need/f/s))
fv0=0.673; g0=(2+fv0)/2
print('timescape lapse ratio gamma0=(2+fv0)/2 =',g0,'=> wall clocks slower by',1-1/g0)
print('boost needed beta: gamma=1.34 ->',np.sqrt(1-1/g0**2),' ; at H0 that is distance',np.sqrt(1-1/g0**2)*c/70,'Mpc (Hubble radius scale)')
print('boost between a wall and void centre 50 Mpc apart: beta=H0 d/c=',70*50/c,' gamma-1=',0.5*(70*50/c)**2)
