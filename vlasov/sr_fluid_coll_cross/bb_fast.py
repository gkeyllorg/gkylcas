# Double-precision evaluator of the pair matrix (see bb_lmat.py), in the frame of Pi_a + Pi_b
# (e0 along zeta_a U_a + zeta_b U_b): returns l00, l01, l11, l22 per kappa n_a n_b.
# Valid for rho_f >~ 0.02 thermal rapidities (cancellation below that; use bb_lmat there).
import numpy as np
from scipy import special as sp
_X, _W = np.polynomial.legendre.leggauss(24)

def thermal_rapidity(za, zb, e=1.0):
    s0, p = za + zb, za*zb
    return np.arccosh(1 + ((s0 + e)**2 - s0*s0)/(2*p))

def lmat_fast(za, zb, rhof, E=42.0):
    s0, p = za + zb, za*zb
    rf, shf = np.cosh(rhof), np.sinh(rhof)
    cut = lambda e: np.arccosh(1 + ((s0 + e)**2 - s0*s0)/(2*p))
    th = cut(1.0)
    marks = {0.0, rhof}
    for e in [0.25, 1, 4, 12, 25, E]:
        c = cut(e)
        for x in (rhof - c, rhof + c, c):
            if x > 0: marks.add(x)
    for f in (0.25, 0.5):
        marks.add(f*min(th, rhof)); marks.add(f*th)
    hi = rhof + cut(E)
    pts = np.array(sorted(m for m in marks if m <= hi))
    pts = pts[np.concatenate(([True], np.diff(pts) > 1e-14*max(hi, 1e-300)))]
    half, mid = 0.5*np.diff(pts)[:, None], 0.5*(pts[1:] + pts[:-1])[:, None]
    rho = (mid + half*_X[None, :]).ravel(); wt = (half*_W[None, :]).ravel()
    ch, sh = np.cosh(rho), np.sinh(rho)
    cm, cp = np.cosh(rho - rhof), np.cosh(rho + rhof)
    sm, sp_ = np.sinh(rho - rhof), np.sinh(rho + rhof)
    zm = np.sqrt(za*za + zb*zb + 2*p*cm); zp = np.sqrt(za*za + zb*zb + 2*p*cp)
    em, ep = np.exp(s0 - zm), np.exp(s0 - zp)
    k0m, k0p = sp.kve(0, zm)*em, sp.kve(0, zp)*ep
    k1m, k1p = sp.kve(1, zm)*em/zm, sp.kve(1, zp)*ep/zp
    pre = 8*np.pi**2/(p*shf)
    d0 = k0m - k0p
    pa = pre*(d0/za + k1m*(za + zb*cm) - k1p*(za + zb*cp))
    pb = pre*(d0/zb + k1m*(zb + za*cm) - k1p*(zb + za*cp))
    pr = pre/shf*(-rf/shf*d0 + p*(k1m*sm + k1p*sp_))
    g = ch*ch/(sh*sh)
    x1a = wt@(g*(-ch*pr/zb - pa - pr*rf/za)); x1b = wt@(g*(ch*pb + ch*rf*pr/zb + pr/za))
    x2a = wt@(g*(ch*pa + ch*rf*pr/za + pr/zb)); x2b = wt@(g*(-ch*pr/za - pb - pr*rf/zb))
    trG = wt@(ch*ch*pre*d0)
    nn = p/(16*np.pi**2*sp.kve(2, za)*sp.kve(2, zb))
    Maa = 2*za*(x1a + rf*x1b); Mab = za*(x2a + rf*x2b) + zb*(rf*x1a + x1b); Mbb = 2*zb*(rf*x2a + x2b)
    A1, B1, C1 = Maa/za**2, Mbb/zb**2, Mab/p
    c, s = np.cosh(rhof/2), np.sinh(rhof/2)
    l00 = nn*(A1 + B1 + 2*C1)/(4*c*c); l11 = nn*(A1 + B1 - 2*C1)/(4*s*s); l01 = nn*(B1 - A1)/(4*c*s)
    l22 = 0.5*(nn*2*trG + l00 - l11)
    # boost from the bisector frame to the frame of Pi_a + Pi_b
    zf = np.sqrt(s0*s0 + 2*p*(rf - 1)); eta = rhof/2 - np.arcsinh(zb*shf/zf)
    ce, se = np.cosh(eta), np.sinh(eta)
    L = np.array([[ce, -se], [-se, ce]]); m = L@np.array([[l00, l01], [l01, l11]])@L.T
    return m[0, 0], m[0, 1], m[1, 1], l22

if __name__ == "__main__":
    import mpmath as mp
    from bb_lmat import lmat
    worst = 0
    for za, zb, y in [(2, 1, 1.0), (100, 30, 0.5), (0.2, 5, 2.0), (1e4, 1e4, 0.05), (0.01, 0.01, 0.3), (1e3, 0.05, 3.0), (5, 5e3, 0.03), (1e5, 2e5, 8.0), (0.5, 0.5, 20.0)]:
        rhof = y*thermal_rapidity(za, zb)
        b = [float(v) for v in lmat(za, zb, rhof)]
        zf = np.sqrt((za+zb)**2 + 2*za*zb*(np.cosh(rhof) - 1)); eta = rhof/2 - np.arcsinh(zb*np.sinh(rhof)/zf)
        ce, se = np.cosh(eta), np.sinh(eta); L = np.array([[ce, -se], [-se, ce]])
        m = L@np.array([[b[0], b[1]], [b[1], b[2]]])@L.T
        ref = [m[0, 0], m[0, 1], m[1, 1], b[3]]; f = lmat_fast(za, zb, rhof)
        err = [abs(f[i] - ref[i])/max(abs(ref[i]), 1e-3*np.sqrt(ref[0]*ref[2])) for i in range(4)]
        worst = max(worst, max(err))
        print(f"za={za:g} zb={zb:g} y={y:g}: l00 {f[0]:.6e} l11 {f[2]:.6e} l22 {f[3]:.6e} corr {f[1]/np.sqrt(f[0]*f[2]):+.4e}  max rel err {max(err):.1e}")
    print("worst", worst)
