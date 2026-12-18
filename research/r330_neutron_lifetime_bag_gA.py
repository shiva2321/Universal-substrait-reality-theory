"""
r330 / E325 -- The neutron-lifetime puzzle against the medium picture (status December 2026).

Question: beam experiments (neutrons counted by the protons they produce) give about 888 s, bottle experiments give about
879 s.  Does the medium's pressure-bag nucleon (E190, E191) say anything, and can it supply a hidden decay channel?

What this script does
  1. Types the lifetime data and the Standard-Model relation tau_n (1 + 3 g_A^2) = 5172.0 s (Czarnecki, Marciano & Sirlin,
     arXiv:1802.01804) and checks which lifetime the measured g_A and V_ud prefer.
  2. Computes the axial coupling g_A of the bag nucleon of E191 (three massless quarks, 1s1/2, MIT boundary condition,
     x = 2.0428): g_A = (5/3) * int(j0^2 - j1^2/3) r^2 dr / int(j0^2 + j1^2) r^2 dr, and the lifetime it would imply.
  3. Asks how accurate a nucleon model must be to touch the puzzle, and what a hidden channel at gravity strength gives.

Run: python3 research/r330_neutron_lifetime_bag_gA.py   (a second; numpy, scipy, matplotlib)
"""
import math
import os
import sys

import numpy as np
from scipy.integrate import quad
from scipy.special import spherical_jn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

NAME = "r330_neutron_lifetime_bag_gA"
R = Report(NAME)

R.section("1. Data and the Standard-Model relation (typed; sources in E325)")
BEAM = (888.0, 2.0)            # in-beam average (proton counting; NIST 887.7(1.2)(1.9))
BOTTLE = (878.4, 0.5)          # bottle average (UCN storage; UCNtau 877.7(0.7), Gravitrap2 881.5(0.9))
JPARC = (877.2, math.hypot(1.7, 3.8))   # J-PARC, electron counting, 877.2 +- 1.7 (stat) +4.0 -3.6 (syst)
gap = BEAM[0] - BOTTLE[0]
gap_s = math.hypot(BEAM[1], BOTTLE[1])
R(f"  beam {BEAM[0]} +- {BEAM[1]} s;  bottle {BOTTLE[0]} +- {BOTTLE[1]} s;  gap {gap:.1f} s = {gap / gap_s:.1f} sigma")
R(f"  J-PARC (electron counting, a beam method that does not count protons): {JPARC[0]} +- {JPARC[1]:.1f}: {abs(JPARC[0] - BEAM[0]) / JPARC[1]:.1f} sigma from the proton-counting beam, {abs(JPARC[0] - BOTTLE[0]) / JPARC[1]:.1f} from the bottle")
K, K_S = 5172.0, 1.1
GA, GA_S = 1.2755, 0.0011
tau_sm = K / (1 + 3 * GA ** 2)
tau_sm_s = tau_sm * math.hypot(K_S / K, 6 * GA * GA_S / (1 + 3 * GA ** 2))
R(f"  tau_n (1 + 3 g_A^2) = {K} +- {K_S} s;  g_A = {GA} +- {GA_S}  ->  tau_n = {tau_sm:.1f} +- {tau_sm_s:.1f} s  (paper: 879.5 +- 1.3)")
R(f"  agrees with the bottle ({abs(tau_sm - BOTTLE[0]) / math.hypot(tau_sm_s, BOTTLE[1]):.1f} sigma) and disagrees with the proton-counting beam ({abs(tau_sm - BEAM[0]) / math.hypot(tau_sm_s, BEAM[1]):.1f} sigma)")
gA_beam = math.sqrt((K / BEAM[0] - 1) / 3)
R(f"  the beam lifetime would need g_A = {gA_beam:.4f} (paper: 1.2681(17)) against measured {GA}: that is {(GA - gA_beam) / GA_S:.1f} sigma of the g_A measurement")
# V_ud from the lifetime with lambda (master formula |V_ud|^2 tau (1+3 g_A^2) = 4908.6(1.9) s)
KV, KV_S = 4908.6, 1.9
VUD_0, VUD_0_S = 0.97420, 0.00021
for lab_, (tau, tau_s) in (("bottle", BOTTLE), ("proton-counting beam", BEAM)):
    vud = math.sqrt(KV / (tau * (1 + 3 * GA ** 2)))
    err = vud * 0.5 * math.sqrt((KV_S / KV) ** 2 + (tau_s / tau) ** 2 + (6 * GA * GA_S / (1 + 3 * GA ** 2)) ** 2)
    R(f"  V_ud from the neutron (g_A = {GA}, tau = {lab_} {tau}): {vud:.5f} +- {err:.5f};  superallowed nuclear decays {VUD_0} +- {VUD_0_S}: "
      f"{abs(vud - VUD_0) / math.hypot(err, VUD_0_S):.1f} sigma apart")
bdark = 1 - BOTTLE[0] / BEAM[0]
R(f"  a hidden channel with no proton would need a branching ratio {bdark:.2%} (a neutron that vanishes {bdark * 100:.1f} % of the time without a proton)")

R.section("2. The bag nucleon's axial coupling (E191's proton and neutron, MIT bag)")
x = 2.04278
num = quad(lambda r: (spherical_jn(0, x * r) ** 2 - spherical_jn(1, x * r) ** 2 / 3) * r * r, 0, 1)[0]
den = quad(lambda r: (spherical_jn(0, x * r) ** 2 + spherical_jn(1, x * r) ** 2) * r * r, 0, 1)[0]
gq = num / den
gA_bag = 5 / 3 * gq
R(f"  quark axial charge  <sigma_z> = {gq:.4f};  g_A = 5/3 * {gq:.4f} = {gA_bag:.4f}   (measured {GA}; textbook MIT-bag value 1.09)")
tau_bag = K / (1 + 3 * gA_bag ** 2)
R(f"  lifetime implied by the bag value: tau_n = {tau_bag:.0f} s   (measured ~ 879 s; {tau_bag / 879.4 - 1:+.0%})")
R(f"  bag g_A is {(1 - gA_bag / GA):.1%} low; the bag leaves out the pion cloud and the centre-of-mass motion (standard remedies: cloudy bag, projection).")
# accuracy needed
dtau_rel = gap / BOTTLE[0]
dga_rel = dtau_rel * (1 + 3 * GA ** 2) / (6 * GA ** 2)
R(f"  accuracy needed to see the beam-bottle difference: tau differs by {dtau_rel:.2%}, i.e. g_A must be known to {dga_rel:.2%}")
R(f"  the bag nucleon is {(1 - gA_bag / GA) / dga_rel:.0f} times too imprecise to touch it; lattice QCD (1-2 %) is not there either.")

R.section("3. A hidden channel from the medium?")
G_N, HBAR, C = 6.67430e-11, 1.054571817e-34, 299792458.0
MN = 1.67492749804e-27
aG = G_N * MN ** 2 / (HBAR * C)
R(f"  gravity-strength coupling of the neutron: alpha_G = G m_n^2/(hbar c) = {aG:.2e}")
R(f"  any decay or conversion through the texture alone has a branching ratio of at most alpha_G ~ {aG:.0e} per unit phase space, against {bdark:.0e} needed:")
R(f"  short by about 10^{math.log10(bdark / aG):.0f}.  The medium has no other neutron channel (no hidden sector in the current theory;")
R("  the earlier second-sector scripts r44, r50, r51 belong to the retired USRT picture).")
R("  A dark decay n -> chi + gamma would also have to pass the 9Be and neutron-star limits; that is particle-physics content the medium lacks.")

R.section("4. Verdict")
R("  The puzzle is now mostly an experimental one: g_A and V_ud (neutron and nuclear) agree with the bottle lifetime, J-PARC's")
R("  non-proton-counting beam agrees with it too, and the proton-counting beam sits 2.6-4.7 sigma high. The medium's nucleon (bag) gives")
R(f"  g_A = {gA_bag:.2f}, 15 % low, hence a lifetime off by {tau_bag / 879.4 - 1:+.0%}: it cannot weigh in at the 1 % that matters. It has no hidden channel")
R(f"  (gravity strength is 10^{math.log10(bdark / aG):.0f} too weak). No shift predicted; neither help nor harm.")
R.save()

# ---------------------------------------------------------------- figure
import matplotlib.pyplot as plt  # noqa: E402
style(plt)
fig, ax = plt.subplots(figsize=(7.6, 4.2))
items = [
    ("beam (proton counting)", BEAM, S2),
    ("J-PARC (electron counting)", JPARC, S1),
    ("bottle average", BOTTLE, S1),
    ("from measured g_A (SM)", (tau_sm, tau_sm_s), S3),
]
for i, (lab_, (v, s), col) in enumerate(items):
    ax.errorbar(v, i, xerr=s, fmt="o", color=col, capsize=3)
    ax.text(868.5, i + 0.18, lab_, fontsize=9, color=INK_2)
ax.axvline(tau_bag, color=MUTED, ls="--")
ax.set_xlim(868, 895)
ax.text(893.8, 3.45, f"bag nucleon: {tau_bag:.0f} s (off scale)", ha="right", fontsize=8, color=INK_2)
ax.set_yticks([])
ax.set_xlabel("neutron lifetime (s)")
ax.set_title("E325: the lifetime from g_A agrees with the bottle; the bag nucleon is 29 % off")
save_fig(fig, NAME, "overview")
