"""r575 (E570): three number checks from round 4 of the Vedic texts study.
A. Surya Siddhanta revolution table vs modern periods (Table from jqjacobs.net/astro/aryabhata.html, Table 3).
B. "A world in every atom" (Yoga Vasistha, Gutenberg vol 2 pt 2, Ch. III 17): can a proton host a universe-sized medium?
C. "A lifetime in a moment" (Yoga Vasistha Lavana/Gadhi type stories): clock-rate ratio needed, in GR terms.
"""
import math

# ---------- A ----------
Y = 4_320_000  # years per mahayuga
SS = dict(earth_rot=1_582_237_828, civil_days=1_577_917_828, moon=57_753_336, synodic=53_433_336,
          mercury=17_937_060, venus=7_022_376, mars=2_296_832, jupiter=364_220, saturn=146_568)
civil = SS['civil_days']
sid_year = civil / Y                          # civil days per sidereal year
print("A. SS sidereal year = %.7f d  (modern 365.256363 d)  diff = %.1f s" % (sid_year, (sid_year-365.256363)*86400))
tropical_mod = 365.242189
print("   SS year vs modern TROPICAL year: diff = %.1f min" % ((sid_year-tropical_mod)*1440))
moon_sid = civil / SS['moon']
print("   SS sidereal month = %.6f d (modern 27.321661)  diff = %.2f s" % (moon_sid, (moon_sid-27.321661)*86400))
syn = civil / SS['synodic']
print("   SS synodic month = %.6f d (modern 29.530589)  diff = %.1f s" % (syn, (syn-29.530589)*86400))
modern = dict(mercury=87.969257, venus=224.700800, mars=686.979600, jupiter=4332.589, saturn=10759.22)
# periods in days: civil_days / revs
for k in modern:
    p = civil / SS[k]
    print("   %-8s SS %.4f d  modern %.4f d  rel. diff %+.2e" % (k, p, modern[k], p/modern[k]-1))
# is the table consistent with random? the fractional agreement of 5 planets: all within 3e-3 (Saturn 6e-4)
print("   Note: SS table matches sky to 1e-5 to 1e-3; it is observation-based, not cosmology.")

# ---------- B ----------
lP = 1.616255e-35
r_p = 0.8409e-15          # proton charge radius, m
R_U = 4.4e26              # comoving radius of observable universe, m
V_p = 4/3*math.pi*r_p**3
V_U = 4/3*math.pi*R_U**3
N_p = V_p / lP**3
N_U = V_U / lP**3
print("\nB. Planck cells in a proton = %.2e ; in the observable universe = %.2e ; ratio = %.1e" % (N_p, N_U, N_U/N_p))
print("   grain size needed inside a proton to host %.1e cells: %.1e m (%.1e l_P)" % (N_U, r_p/ (N_U**(1/3)), 1/(N_U**(1/3))*r_p/lP))
A_p = 4*math.pi*r_p**2
S_p = A_p/(4*lP**2)       # holographic bound in nats
S_U = 1e122 * 1.0         # order of the holographic bound on the observable universe (A/4lP^2 ~ 2.3e122)
A_U = 4*math.pi*R_U**2
print("   Holographic bound of a proton = %.1e nats ; of observable universe = %.1e nats" % (S_p, A_U/(4*lP**2)))
print("   A universe-sized copy needs %.0e times the proton's bound" % ((A_U/(4*lP**2))/S_p))
# present-day universe entropy is ~1e104 (Egan-Lineweaver 3e104 k) ; needed in a proton:
print("   Even just the present entropy of the Universe (~3e104) exceeds proton bound by %.0e" % (3e104/S_p))

# ---------- C ----------
life = 70*365.25*86400
for moment in (1.0, 60.0):
    ratio = life/moment
    # Schwarzschild static observer: dtau/dt = sqrt(1 - rs/r). Need dtau/dt = 1/ratio for far clock time = life, local = moment
    # (r-rs)/rs = (1/ratio)^2
    eps = 1/ratio**2
    rs = 2*6.674e-11*1.989e30*10/ (2.998e8)**2   # 10 solar masses
    print("\nC. lifetime(70 y) in %.0f s: clock-rate ratio %.2e -> (r-rs)/rs = %.1e ; for rs=%.1f km: height above horizon %.1e m (l_P = 1.6e-35 m)"
          % (moment, ratio, eps, rs/1e3, eps*rs))
    # tidal acceleration across 2 m at that point, order: c^2 rs/ r^3 * 2m
    a = (2.998e8)**2*rs/(rs**3)*2.0
    print("   tidal accel across 2 m ~ %.1e m/s^2 (= %.1e g)" % (a, a/9.81))
