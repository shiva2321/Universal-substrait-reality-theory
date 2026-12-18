"""E461/r469: expansion as growth of new grains, with the growth rate tied to the entropy matter makes.
Dark-energy density tracks (A) cumulative entropy made by stars/BHs, S_cum(z), or (B) its rate dS/dt, shape
from the Madau-Dickinson star-formation history (SFR as entropy proxy; BH accretion has the same shape within ~x2 in z).
rho_DE(z)/rho_DE0 = (1-f) + f*g(z).  Data: Pantheon+ (full cov, z>0.023, offset marginalised) +
Planck theta* and omega_m,omega_b priors + DESI DR2 BAO [typed from memory, with correlations]."""
import numpy as np
from scipy.integrate import cumulative_trapezoid, quad
from scipy.optimize import minimize
exec(open('r465_timescape_sn.py').read().split("res={}")[0].split("# LCDM")[0].replace("print(","(lambda *a,**k:None)("))
c=299792.458
zgrid=np.linspace(0,1200,120001)
def sfr(zz): return 0.015*(1+zz)**2.7/(1+((1+zz)/2.9)**5.6)
# shapes from LCDM(0.31,0.68) time mapping
Hl=lambda zz: np.sqrt(0.31*(1+zz)**3+0.69)
zz=np.linspace(0,20,20001); dtdz=1/((1+zz)*Hl(zz))
Sc=cumulative_trapezoid((sfr(zz)*dtdz)[::-1],-zz[::-1],initial=0)  # integrate from high z down? do properly:
# cumulative from early times to z: S(z)=int_z^20 sfr dt
Sz=np.concatenate([[0],cumulative_trapezoid((sfr(zz)*dtdz)[::-1],zz[::-1]*-1,initial=0)[1:]])[::-1]
Sz=np.abs(cumulative_trapezoid((sfr(zz)*dtdz)[::-1],zz[::-1],initial=0))[::-1]  # int_z^20 ... positive
gA=lambda x: np.interp(x,zz,Sz/Sz[0]) if False else None
SA=Sz/Sz[0]; gA=lambda x: np.interp(x,zz,SA)
print('cumulative-entropy shape: g(z=0.5)=%.2f g(1)=%.2f g(2)=%.2f ; rate shape g(0.5)=%.2f g(1)=%.2f g(2)=%.2f'%(gA(.5),gA(1),gA(2),sfr(.5)/sfr(0),sfr(1)/sfr(0),sfr(2)/sfr(0)))
gB=lambda x: sfr(np.minimum(x,20))/sfr(0)
def make(shape,f):
    if shape=='A': g=lambda x: np.where(x<20,(1-f)+f*gA(np.minimum(x,20)),(1-f)+f*0)
    elif shape=='B': g=lambda x: (1-f)+f*gB(x)
    elif shape=='C': g=lambda x: 1+0*x
    return g
wr=4.18e-5
def Hfun(zv,Om,h,g,w0=None,wa=None):
    Or=wr/h**2
    if w0 is None: de=g(zv)
    else: a=1/(1+zv); de=(1+zv)**(3*(1+w0+wa))*np.exp(-3*wa*zv/(1+zv))
    return np.sqrt(Om*(1+zv)**3+Or*(1+zv)**4+(1-Om-Or)*de)
zs=np.linspace(0,1200,60001)
def dists(Om,h,g,w0=None,wa=None):
    E=Hfun(zs,Om,h,g,w0,wa); Dc=cumulative_trapezoid(1/E,zs,initial=0)  # c/H0 units
    ob=0.02237; ogam=2.47e-5; R=lambda zv:3*ob/(4*ogam)/(1+zv)
    cs=1/np.sqrt(3*(1+R(zs)))
    rs_int=cumulative_trapezoid(cs/E,zs,initial=0)  # from 0..z ; r_s(z)=int_z^inf, approximate infinity at 1200 + tail
    tail=(lambda zmax: 0)(1200)
    return E,Dc,rs_int
zl=np.logspace(0,9,40001)-1+0.0
def rs_acc(Om,h,g,w0,wa,zv):
    m=zl>=zv
    zq=zl[m]; zq=np.concatenate([[zv],zq])
    Ev=Hfun(zq,Om,h,g,w0,wa)
    ob=0.02237; ogam=2.47e-5; Rr=3*ob/(4*ogam)/(1+zq); cs=1/np.sqrt(3*(1+Rr))
    return np.trapezoid(cs/Ev,zq)*c/(100*h)
def zstar(Om,h):
    wb=0.02237; wm=Om*h**2
    g1=0.0783*wb**-0.238/(1+39.5*wb**0.763); g2=0.560/(1+21.1*wb**1.81)
    return 1048*(1+0.00124*wb**-0.738)*(1+g1*wm**g2)
def zdrag(Om,h):
    wb=0.02237; wm=Om*h**2
    b1=0.313*wm**-0.419*(1+0.607*wm**0.674); b2=0.238*wm**0.223
    return 1291*wm**0.251/(1+0.659*wm**0.828)*(1+b1*wb**b2)
def rs_at(E,rsint,zv): # sound horizon int_zv^1200 (tail neglected, ~0.3% error common to all models)
    return np.interp(1200,zs,rsint)-np.interp(zv,zs,rsint)
bao=[ (0.510,13.588,.167,21.863,.425,-.459),(0.706,17.351,.177,19.455,.330,-.404),(0.934,21.576,.152,17.641,.193,-.416),
      (1.321,27.601,.318,14.176,.221,-.434),(1.484,30.512,.760,12.817,.516,-.500),(2.330,38.988,.531,8.632,.101,-.431)]
def chi2_all(Om,h,g,w0=None,wa=None,use_bao=True,detail=False):
    if not(0.05<Om<0.9 and 0.4<h<0.95): return 1e9
    E,Dc,rsi=dists(Om,h,g,w0,wa)
    # CMB
    zst=zstar(Om,h); rs=rs_acc(Om,h,g,w0,wa,zst)
    DM=np.interp(zst,zs,Dc)*c/(100*h); th=rs/DM
    chi=((th-1.04110e-2)/3.1e-5*10)**2*0+((100*th-1.04110)/0.00031)**2
    chi+=((Om*h**2-0.1430)/0.0011)**2
    # SN shape
    mu=5*np.log10((1+zh)*np.interp(z,zs,Dc)); csn=chi2_from_mu(mu)[0]
    chb=0
    if use_bao:
        rd=rs_acc(Om,h,g,w0,wa,zdrag(Om,h))
        for zb,dm,sdm,dh,sdh,r in bao:
            Dm=np.interp(zb,zs,Dc)*c/(100*h)/rd; Dh=c/(100*h*np.interp(zb,zs,E))/rd
            d=np.array([Dm-dm,Dh-dh]); Cv=np.array([[sdm**2,r*sdm*sdh],[r*sdm*sdh,sdh**2]]); chb+=d@np.linalg.solve(Cv,d)
    if detail: return csn,chi,chb
    return csn+chi+chb
def fit(shape=None,f0=None,cpl=False,use_bao=True):
    if cpl: fn=lambda p: chi2_all(p[0],p[1],None,p[2],p[3],use_bao); x0=[0.31,0.68,-0.9,0.0]
    elif shape=='C': fn=lambda p: chi2_all(p[0],p[1],make('C',0),use_bao=use_bao); x0=[0.31,0.68]
    else: fn=lambda p: chi2_all(p[0],p[1],make(shape,p[2]),use_bao=use_bao); x0=[0.31,0.68,0.05]
    o=minimize(fn,x0,method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-3,maxiter=1500))
    return o
onef=lambda x:1+0*x
_,Dc_,_=dists(0.315,0.674,onef); zst_=zstar(0.315,0.674)
print('SANITY LCDM .315/.674: 100theta*=%.4f (1.0411)  rd=%.1f (147.1)'%(100*rs_acc(0.315,0.674,onef,None,None,zst_)/(np.interp(zst_,zs,Dc_)*c/67.4),rs_acc(0.315,0.674,onef,None,None,zdrag(0.315,0.674))))
for ub in (True,False):
    print('--- BAO included' if ub else '--- no BAO (SN + CMB theta*, omega_m)')
    o0=fit('C',use_bao=ub); print('LCDM  Om %.4f h %.4f chi2 %.2f'%(o0.x[0],o0.x[1],o0.fun), 'split sn/cmb/bao',[round(v,1) for v in chi2_all(o0.x[0],o0.x[1],make('C',0),use_bao=ub,detail=True)])
    oc=fit(cpl=True,use_bao=ub); print('w0wa  Om %.4f h %.4f w0 %.2f wa %.2f chi2 %.2f  (d %.2f)'%(*oc.x,oc.fun,oc.fun-o0.fun))
    for sh,name in (('A','cumulative entropy S_cum'),('B','entropy rate dS/dt')):
        o=fit(sh,use_bao=ub); f=o.x[2]
        print('%s f=%.3f Om %.4f h %.4f chi2 %.2f (d %.2f)'%(name,f,o.x[0],o.x[1],o.fun,o.fun-o0.fun))
        # forced f=1 (pure tracking, Lambda fully entropy-made)
        fn=lambda p: chi2_all(p[0],p[1],make(sh,1.0),use_bao=ub)
        o1=minimize(fn,[0.3,0.68],method='Nelder-Mead'); print('   pure tracking f=1: chi2 %.1f (d %.1f) Om %.3f h %.3f'%(o1.fun,o1.fun-o0.fun,*o1.x))
