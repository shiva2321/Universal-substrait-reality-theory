"""
r225 / E220 -- Knots as trapped energy: how does the energy of a knotted soliton grow with its knot number?

Model: Faddeev-Skyrme (the standard field theory that has knotted solitons, "hopfions").
  n(x) in S^2,  E = 1/(32 pi^2) * Int [ (d_i n)^2 + 1/2 F_ij F_ij ] d^3x,  F_ij = n.(d_i n x d_j n)
  Hopf number Q = integer (how many times any two field lines are linked).
Axially symmetric states (m,n) have Q = m*n and reduce to a 2D problem: n = Rz(m phi) N(rho,z).
We minimise the energy for each (m,n) from a Hopf-map starting point, check that the Hopf number is kept,
and measure E(Q), the energy-weighted size R(Q) and the combination M*R.

Inputs: none fitted. Prior art for the normalisation and for E_1: Battye & Sutcliffe PRL 81, 4798 (1998);
Sutcliffe, Proc. R. Soc. A 463, 3001 (2007) [E_1 = 1.204 in units 1/(32 pi^2 sqrt2) -> 1.703 in the units used here].

Run: python3 research/r225_hopfion_energy_vs_charge.py   (about 17 min; needs jax, scipy; add --reuse to re-print from the saved table)
"""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import INK_2, MUTED, S1, S2, S3, Report, save_fig, style  # noqa: E402

import jax  # noqa: E402
import jax.numpy as jnp  # noqa: E402
from scipy.optimize import minimize  # noqa: E402

jax.config.update("jax_enable_x64", True)

NAME = "r225_hopfion_energy_vs_charge"


def grid(Rmax, Zmax, h):
    nr = int(round(Rmax / h)) + 1
    nz = int(round(2 * Zmax / h)) + 1
    return np.arange(nr) * h, -Zmax + np.arange(nz) * h


def make_energy(rho, z, m, h):
    nr, nz = len(rho), len(z)
    rc = (rho[:-1] + 0.5 * h)[:, None]
    zc = 0.5 * (z[:-1] + z[1:])[None, :]

    def full(phi):
        v = phi.reshape(3, nr - 2, nz - 2)
        v = v / jnp.sqrt((v ** 2).sum(0))
        N = jnp.zeros((3, nr, nz)).at[2].set(1.0)
        return N.at[:, 1:-1, 1:-1].set(v)

    def parts(N):
        # Each cell corner uses the two edge differences meeting at it, so no lattice mode is invisible.
        c = {(a, b): N[:, a:nr - 1 + a, b:nz - 1 + b] for a in (0, 1) for b in (0, 1)}
        Nr_b = {b: (c[(1, b)] - c[(0, b)]) / h for b in (0, 1)}
        Nz_a = {a: (c[(a, 1)] - c[(a, 0)]) / h for a in (0, 1)}
        w = 2 * np.pi * rc * h * h / (32 * np.pi ** 2)
        E2 = E4 = DEG = 0.0
        cell = 0.0
        for a in (0, 1):
            for b in (0, 1):
                Nc = c[(a, b)]
                Nr, Nz = Nr_b[b], Nz_a[a]
                perp = jnp.stack([-Nc[1], Nc[0], jnp.zeros_like(Nc[0])])
                ab2 = Nc[0] ** 2 + Nc[1] ** 2
                e2 = (Nr ** 2).sum(0) + (Nz ** 2).sum(0) + m ** 2 * ab2 / rc ** 2
                crz = jnp.cross(Nr, Nz, axis=0)
                cr = jnp.cross(Nr, perp, axis=0)
                cz = jnp.cross(Nz, perp, axis=0)
                e4 = (crz ** 2).sum(0) + m ** 2 * ((cr ** 2).sum(0) + (cz ** 2).sum(0)) / rc ** 2
                E2 = E2 + 0.25 * (e2 * w).sum()
                E4 = E4 + 0.25 * (e4 * w).sum()
                cell = cell + 0.25 * (e2 + e4) * w
                DEG = DEG + 0.25 * ((Nc * crz).sum(0) * h * h / (4 * np.pi)).sum()
        r2 = (cell * (rc ** 2 + zc ** 2)).sum() / cell.sum()
        return E2, E4, DEG, jnp.sqrt(r2)

    def energy(phi):
        a, b, _, _ = parts(full(phi))
        return a + b

    return full, parts, energy


def init_mn(rho, z, m, n, R0):
    """S^3 -> S^2: xi = (Z0^n, Z1^m)/norm at phi = 0; Hopf number Q = m*n."""
    Rr, Zz = np.meshgrid(rho, z, indexing="ij")
    r = np.sqrt(Rr ** 2 + Zz ** 2) + 1e-12
    th = np.arccos(Zz / r)
    f = np.pi * np.exp(-(r / R0) ** 2)
    Z0 = np.cos(f) + 1j * np.sin(f) * np.cos(th)
    Z1 = np.sin(f) * np.sin(th)
    A, B = Z0 ** n, Z1 ** m
    nrm = np.sqrt(np.abs(A) ** 2 + np.abs(B) ** 2)
    A, B = A / nrm, B / nrm
    return np.stack([2 * np.real(np.conj(A) * B), 2 * np.imag(np.conj(A) * B), np.abs(A) ** 2 - np.abs(B) ** 2])


def relax(m, n, h, Rmax, R0, maxiter=4000):
    rho, z = grid(Rmax, Rmax, h)
    full, parts, energy = make_energy(rho, z, m, h)
    vg = jax.jit(jax.value_and_grad(energy))
    pj = jax.jit(lambda p: parts(full(p)))
    phi0 = init_mn(rho, z, m, n, R0)[:, 1:-1, 1:-1].ravel()

    def fun(x):
        v, g = vg(x)
        return float(v), np.asarray(g)

    res = minimize(fun, phi0, jac=True, method="L-BFGS-B",
                   options=dict(maxiter=maxiter, maxcor=30, gtol=1e-10, ftol=1e-15))
    E2, E4, deg, rr = [float(t) for t in pj(res.x)]
    return dict(m=m, n=n, Q=m * n, E=E2 + E4, E2=E2, E4=E4, deg=deg, rms=rr, nit=res.nit)


CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "r225_hopfion_table.json")


def relax_cached(m, n, h, Rmax, R0, reuse):
    key = f"{m},{n},{h},{Rmax},{R0}"
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    if reuse and key in cache:
        return cache[key]
    d = relax(m, n, h, Rmax, R0)
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    cache[key] = d
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    json.dump(cache, open(CACHE, "w"))
    return d


def main():
    reuse = "--reuse" in sys.argv
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    R = Report(NAME)
    R("r225 / E220 -- energy of knotted solitons (hopfions, Faddeev-Skyrme model) versus their knot number Q")
    R("Units: E = (1/32pi^2) Int[(dn)^2 + 1/2 F^2]; Sutcliffe's E_1 = 1.204 in 1/(32pi^2 sqrt2) units = 1.703 here.")

    R.section("A. Grid check on Q = 1 (m=n=1)")
    conv = []
    for h in (0.12, 0.09, 0.07):
        t = time.time()
        d = relax_cached(1, 1, h, 9.0, 1.5, reuse)
        conv.append((h, d["E"], d["rms"], d["deg"]))
        R(f"  h = {h:5.2f}: E = {d['E']:.4f}  (E2={d['E2']:.4f}, E4={d['E4']:.4f})  rms radius = {d['rms']:.3f}  "
          f"Hopf-degree of N = {d['deg']:.4f}  [{time.time() - t:.0f} s]")
    # Richardson-like (error ~ h^p): use last two
    h1, e1 = conv[-2][0], conv[-2][1]
    h2, e2 = conv[-1][0], conv[-1][1]
    e_inf = e2 + (e2 - e1) * h2 ** 2 / (h1 ** 2 - h2 ** 2)
    R(f"  extrapolated (error ~ h^2): E_1 = {e_inf:.4f}   published 1.204*sqrt2 = {1.204 * np.sqrt(2):.4f}")
    R(f"  difference from the published value: {100 * (e_inf / (1.204 * np.sqrt(2)) - 1):+.1f} %")

    R.section("B. Energy and size for axially symmetric knots (m,n), Q = m*n")
    h = 0.09
    states = [(1, 1, 1.5, 9.0), (2, 1, 2.0, 9.0), (1, 2, 2.0, 9.0), (3, 1, 2.3, 10.0), (1, 3, 2.3, 10.0),
              (2, 2, 2.3, 10.0), (4, 1, 2.5, 11.0), (3, 2, 2.5, 11.0), (2, 3, 2.5, 11.0), (3, 3, 3.0, 12.0),
              (4, 3, 3.2, 12.0), (4, 4, 3.5, 13.0)]
    rows = []
    R("   (m,n)   Q     E        E2/E4   Hopf-degree  rms radius   E/Q^(3/4)   iterations")
    for (m, n, R0, Rmax) in states:
        t = time.time()
        d = relax_cached(m, n, h, Rmax, R0, reuse)
        rows.append(d)
        R(f"   ({m},{n})   {d['Q']:2d}   {d['E']:7.4f}   {d['E2'] / d['E4']:5.3f}   {d['deg']:8.4f}   "
          f"{d['rms']:7.3f}     {d['E'] / d['Q'] ** 0.75:6.3f}     {d['nit']:5d}  [{time.time() - t:.0f} s]")
    # lowest energy per Q among those found
    best = {}
    for d in rows:
        if d["Q"] not in best or d["E"] < best[d["Q"]]["E"]:
            best[d["Q"]] = d
    Qs = np.array(sorted(best))
    Es = np.array([best[q]["E"] for q in Qs])
    Rs = np.array([best[q]["rms"] for q in Qs])
    p, lnc = np.polyfit(np.log(Qs), np.log(Es), 1)
    ps, lnc_s = np.polyfit(np.log(Qs), np.log(Rs), 1)
    R("")
    R(f"  best energy per Q (an upper bound on the true minimum): Q = {list(map(int, Qs))}")
    R(f"  fit E = a Q^p over these: p = {p:.3f}, a = {np.exp(lnc):.3f}  (theory: p = 3/4 exactly in the large-Q limit)")
    R(f"  fit rms radius = b Q^s: s = {ps:.3f}, b = {np.exp(lnc_s):.3f}  (scaling expectation s = 1/4)")
    R(f"  energy ratios E(Q)/E(1): " + ", ".join(f"Q={int(q)}: {e / Es[0]:.2f}" for q, e in zip(Qs, Es)))

    R.section("C. What the muon and tau would need")
    R("  If m ~ Q^p (electron Q = 1 for the ratio), the knot-number ratios needed are ratio^(1/p):")
    R("      p            mu/e = 206.77     tau/e = 3477.2     tau/mu = 16.82")
    for lab, pp in (("1 (BPS-like)", 1.0), (f"{p:.3f} (fit, Q<=16)", p), ("3/4 (large Q)", 0.75)):
        R(f"   {lab:18s}  {206.7682830 ** (1 / pp):10.0f}      {3477.23 ** (1 / pp):10.0f}      {(3477.23 / 206.7682830) ** (1 / pp):7.1f}")
    R("  Inside the computed range (Q <= 16) the largest energy ratio is E(16)/E(1) = " + f"{Es[-1] / Es[0]:.1f}" + ";")
    R("  Q = 2 and 3 give 1.6 and 2.3 times the electron's mass, nothing like 207.")

    R.section("D. Size times mass (a measure of how classical the knot is)")
    R("  In any model with a dimensionless coupling b multiplying the quartic term, M*R/(hbar c) = 32 pi^2 b * E_hat * r_hat.")
    R("  That product is also the soliton's action in units of hbar: a soliton is semiclassical only if it is >> 1.")
    R(f"  here (E_hat * r_hat) for Q = 1 : {Es[0] * Rs[0]:.3f};  for Q = {int(Qs[-1])}: {Es[-1] * Rs[-1]:.2f}")
    R(f"  M*R grows like Q^{p + ps:.2f} (theory: Q^1).")
    # point-likeness limits
    from common import m_e_MeV, m_mu_MeV, m_tau_MeV
    hbarc = 197.3269804  # MeV fm
    R_lim_m = 2.8e-19
    R_lim_fm = R_lim_m * 1e15
    R(f"  limit used: lepton radius < {R_lim_m:.1e} m (E191, LEP Bhabha scattering; same value assumed for mu, tau)")
    need = {}
    for nm, mm in (("electron", m_e_MeV[0]), ("muon", m_mu_MeV[0]), ("tau", m_tau_MeV[0])):
        need[nm] = mm * R_lim_fm / hbarc
        R(f"  {nm:8s}: M*R/(hbar c) <= {need[nm]:.2e}")
    base = 32 * np.pi ** 2 * Es[0] * Rs[0]
    R(f"  Q=1 hopfion: M*R/(hbar c) = {base:.0f} * b   (b = dimensionless coefficient of the quartic term; b = 1/(2 e^2) if")
    R("  that term is written (1/4e^2) F_ij F_ij). For comparison the proton has M*R_rms = 4.0 hbar c (E191), a bag has >= 1.99.")
    for bb in (1.0, 0.1, 0.01):
        R(f"     b = {bb:5.2f}: Q=1 hopfion M*R/(hbar c) = {base * bb:8.1f}")
    for nm in need:
        R(f"     to reach the {nm}'s limit b would have to be <= {need[nm] / base:.1e}")
    R("  A semiclassical knot has b >~ 0.01 (the nucleon's strongly coupled regime); b ~ 1e-9 .. 1e-6 would make the action")
    R("  of the knot a millionth of hbar, so there would be no classical knot to speak of.")

    R.save()

    style(plt)
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.6))
    a = ax[0]
    qq = np.logspace(0, 5, 100)
    a.loglog(qq, qq ** 0.75, color=MUTED, ls="--", lw=1.4)
    a.loglog(qq, qq, color=MUTED, ls=":", lw=1.4)
    a.text(3e3, 3e3 ** 0.75 * 0.45, "E ~ Q^(3/4)", color=INK_2, rotation=27)
    a.text(1.5e3, 3.0e3, "E ~ Q", color=INK_2, rotation=33)
    a.loglog(Qs, Es / Es[0], "o", color="#0b0b0b", ms=7, label="computed here (best state per Q)")
    a.axhline(206.77, color=S2, lw=1.2)
    a.axhline(3477.2, color=S3, lw=1.2)
    a.text(1.2, 206.77 * 1.25, "muon/electron = 207", color=S2)
    a.text(1.2, 3477.2 * 1.25, "tau/electron = 3477", color=S3)
    a.set_xlabel("knot number Q")
    a.set_ylabel("energy / energy of Q = 1")
    a.set_title("Knot energy grows like Q^(3/4) to Q:\n207 and 3477 need Q of hundreds to tens of thousands")
    a.set_ylim(0.7, 1e4)
    a.legend(loc="lower right")
    b = ax[1]
    names = ["electron", "muon", "tau"]
    lim = [need[k] for k in names]
    b.barh(range(3), lim, color=[S1, S2, S3])
    b.set_xscale("log")
    b.set_yticks(range(3))
    b.set_yticklabels(names)
    b.axvline(1.0, color=MUTED, ls="--", lw=1.4)
    b.text(1.3, 2.35, "action = hbar", color=INK_2)
    b.axvspan(base * 1e-2, base * 1.0, color=MUTED, alpha=0.18)
    b.text(base * 0.02, 0.45, "Q=1 hopfion for\nb = 0.01 .. 1", color=INK_2, ha="left")
    for i, v in enumerate(lim):
        b.text(v * 1.4, i, f"{v:.1e}", va="center", color=INK_2)
    b.set_xlim(1e-8, 1e5)
    b.set_xlabel("M R / (hbar c)")
    b.set_title("Allowed size x mass of a point-like lepton vs a soliton knot")
    fig.tight_layout()
    save_fig(fig, NAME, "overview")


if __name__ == "__main__":
    main()
