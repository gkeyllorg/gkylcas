# Pair matrix of the Beliaev-Budker exchange of two drifting Maxwell-Juttner fluids,
#   R_a^nu = -kappa n_a n_b l^{nu mu} (U_a/T_a - U_b/T_b)_mu      (n: proper densities, c = 1),
# in the bisector frame: e0 = mean four-velocity direction, e1 = unit vector in the plane of the
# two four-velocities with U_a = cosh(rho_f/2) e0 + sinh(rho_f/2) e1, U_b the mirror image.
# Returns (l00, l01, l11, l22); l22 = l33 are the components transverse to the plane.
# High-precision reference (mpmath): all cancellations are absorbed by the working precision.
import mpmath as mp
mp.mp.dps = 30

_GL = {}
def _gl(n):
    if n not in _GL:
        import numpy as np
        x, w = np.polynomial.legendre.leggauss(n)
        _GL[n] = ([mp.mpf(float(v)) for v in x], [mp.mpf(float(v)) for v in w])
    return _GL[n]

def lmat(za, zb, rhof, E=45, deg=None, check=False):
    za, zb, rhof = mp.mpf(za), mp.mpf(zb), mp.mpf(rhof)
    s0, p = za + zb, za*zb
    rf, shf = mp.cosh(rhof), mp.sinh(rhof)
    pre = 8*mp.pi**2/(p*shf)
    def integrand(rho):
        ch, sh = mp.cosh(rho), mp.sinh(rho)
        cm, cp = mp.cosh(rho - rhof), mp.cosh(rho + rhof)
        sm, sp = mp.sinh(rho - rhof), mp.sinh(rho + rhof)
        zm = mp.sqrt(za*za + zb*zb + 2*p*cm); zp = mp.sqrt(za*za + zb*zb + 2*p*cp)
        em, ep = mp.exp(s0 - zm), mp.exp(s0 - zp)          # scaled by exp(za + zb)
        k0m, k0p = mp.besselk(0, zm)*mp.exp(zm)*em, mp.besselk(0, zp)*mp.exp(zp)*ep
        k1m, k1p = mp.besselk(1, zm)*mp.exp(zm)*em/zm, mp.besselk(1, zp)*mp.exp(zp)*ep/zp
        d0 = k0m - k0p
        Phi = pre*d0
        pa = pre*(d0/za + k1m*(za + zb*cm) - k1p*(za + zb*cp))
        pb = pre*(d0/zb + k1m*(zb + za*cm) - k1p*(zb + za*cp))
        pr = pre/shf*(-rf/shf*d0 + p*(k1m*sm + k1p*sp))
        g = ch*ch/(sh*sh)                                   # sinh(rho) r^2/w^3
        x1a = g*(-ch*pr/zb - pa - pr*rf/za)
        x1b = g*(ch*pb + ch*rf*pr/zb + pr/za)
        x2a = g*(ch*pa + ch*rf*pr/za + pr/zb)
        x2b = g*(-ch*pr/za - pb - pr*rf/zb)
        return [x1a, x1b, x2a, x2b, ch*ch*Phi]
    # panels: scale of the thermal relative rapidity, cut where exp(-(z - s0)) < exp(-E)
    cut = lambda e: mp.acosh(1 + ((s0 + e)**2 - s0*s0)/(2*p))
    th = cut(1)
    marks = {mp.mpf(0)}
    for e in [0.25, 1, 4, 12, 25, E]:
        c = cut(e)
        for x in (rhof - c, rhof + c, c):
            if x > 0: marks.add(x)
    marks.add(rhof)
    for f in (0.25, 0.5):
        marks.add(f*min(th, rhof)); marks.add(f*th)
    hi = rhof + cut(E)
    pts = sorted(m for m in marks if m <= hi)
    deg = deg or 20
    xs, ws = _gl(deg)
    tot = [mp.mpf(0)]*5
    for lo_, hi_ in zip(pts[:-1], pts[1:]):
        if hi_ - lo_ < mp.mpf(10)**(-20): continue
        half, mid = (hi_ - lo_)/2, (hi_ + lo_)/2
        for x, w in zip(xs, ws):
            v = integrand(mid + half*x)
            tot = [tot[j] + half*w*v[j] for j in range(5)]
    x1a, x1b, x2a, x2b, trG = tot
    nn = p/(16*mp.pi**2*mp.besselk(2, za)*mp.exp(za)*mp.besselk(2, zb)*mp.exp(zb))
    Maa = 2*za*(x1a + rf*x1b); Mab = 2*zb*(rf*x1a + x1b); Mab2 = 2*za*(x2a + rf*x2b); Mbb = 2*zb*(rf*x2a + x2b)
    A1, B1, C1 = Maa/za**2, Mbb/zb**2, 0.5*(Mab + Mab2)/p
    c, s = mp.cosh(rhof/2), mp.sinh(rhof/2)
    l00 = nn*(A1 + B1 + 2*C1)/(4*c*c); l11 = nn*(A1 + B1 - 2*C1)/(4*s*s); l01 = nn*(B1 - A1)/(4*c*s)
    l22 = 0.5*(nn*2*trG + l00 - l11)
    if check:
        return (l00, l01, l11, l22), abs(Mab/Mab2 - 1)
    return l00, l01, l11, l22

def closed0(za, zb):
    # zero-drift values: l00 = e0, l11 = l22 = a0
    za, zb = mp.mpf(za), mp.mpf(zb); s, p = za + zb, za*zb
    k0, k1 = mp.besselk(0, s)*mp.exp(s), mp.besselk(1, s)*mp.exp(s)
    k2 = mp.besselk(2, za)*mp.exp(za)*mp.besselk(2, zb)*mp.exp(zb)
    xiT = 4*(p*p + 2*p + 2*s*s)*k0 + 4*(p*p + 2*p*s*s + 6*s*s)*k1/s
    xiE = 4*p*((p*p + 2*s*s)/(p*s)*k1 + 2*k0)
    return xiE/(2*p*p*k2), xiT/(6*p*p*k2)

if __name__ == "__main__":
    import time
    for za, zb, rhof in [(1, 1, 1e-6), (100, 100, 1e-7), (3, 0.5, 1e-6), (2, 2, 1.0), (100, 30, 0.3), (0.2, 5, 3.0), (1e4, 1e4, 0.02), (0.01, 0.01, 6)]:
        t0 = time.time(); (l, err) = lmat(za, zb, rhof, check=True); t1 = time.time()
        (l2, _) = lmat(za, zb, rhof, deg=32, check=True)
        e0, a0 = closed0(za, zb)
        conv = max(abs(l[i]/l2[i] - 1) if l2[i] != 0 else 0 for i in range(4))
        det = l[0]*l[2] - l[1]**2
        print(f"za={za:g} zb={zb:g} rho_f={rhof:g}: l00/e0 {mp.nstr(l[0]/e0, 9)} l11/a0 {mp.nstr(l[2]/a0, 9)} l22/a0 {mp.nstr(l[3]/a0, 9)}"
              f" l01 {mp.nstr(l[1], 5)} corr {mp.nstr(l[1]/mp.sqrt(l[0]*l[2]), 5)} | Mab sym {mp.nstr(err, 2)} quad conv {mp.nstr(conv, 2)} t {t1-t0:.2f}s")
