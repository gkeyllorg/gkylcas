# Generator of the table of the Beliaev-Budker pair matrix of two drifting Maxwell-Juttner fluids.
# Grid: x_a = ln(Theta_a), x_b = ln(Theta_b) uniform on [LTH_MIN, LTH_MAX]; t = y/(1 + y) uniform on
# [0, (NT-1) DT], y = rho_c/sqrt(2 sig2), rho_c = min(rho_f, RHO_MAX). Table functions (bb_norm.py):
#   T0 = ln(lam0/lam0_ref), T1 = [ln(lam1/l22) + ln(1 + w^2/(2A))] (1 + y^2)/y^2,
#   T2 = ln(l22/N2), T3 = logit(phi) - logit(phi_ref).
import sys, numpy as np, mpmath as mp, multiprocessing as mpc
from bb_norm import reference
from bb_fast import lmat_fast
from bb_eig import eig

NTH, LTH_MIN, LTH_MAX = 25, np.log(1e-5), np.log(1e3)
NT, DT, RHO_MAX = 32, 1.0/32, 12.0

def funcs_from(tha, thb, rhof, phi, lam0, lam1, l22):
    ref = reference(tha, thb, rhof); y = float(ref['y'])
    va, vb = tha/(1 + tha), thb/(1 + thb)
    A = va*np.cosh(float(ref['fb'])*rhof)**2 + vb*np.cosh(float(ref['fa'])*rhof)**2
    G = np.log(lam1/l22) + np.log1p(np.sinh(rhof)**2/(2*A))
    return np.array([np.log(lam0/float(ref['lam0'])), G*(1 + y*y)/(y*y), np.log(l22/float(ref['N2'])),
                     np.log(phi/(1 - phi)) - np.log(float(ref['fa'])/float(ref['fb']))])

def eig_double(za, zb, rhof):
    # eigen-frame from the double-precision matrix (frame of Pi_a + Pi_b), or None if ill-conditioned
    l00, l01, l11, l22 = lmat_fast(za, zb, rhof)
    if not np.isfinite(l00 + l01 + l11 + l22) or 1 - l01*l01/(l00*l11) < 1e-5: return None
    eta = 0.5*np.arctanh(2*l01/(l00 + l11)); ch, sh = np.cosh(eta), np.sinh(eta)
    lam0 = ch*ch*l00 - 2*ch*sh*l01 + sh*sh*l11; lam1 = sh*sh*l00 - 2*ch*sh*l01 + ch*ch*l11
    s0, p = za + zb, za*zb
    zf = np.sqrt(s0*s0 + 2*p*(np.cosh(rhof) - 1)); rho_a = np.arcsinh(zb*np.sinh(rhof)/zf)
    return (rho_a - eta)/rhof, lam0, lam1, l22

def point(tha, thb, rhof, force_mp=False):
    za, zb = 1/tha, 1/thb
    if not force_mp and max(za, zb) <= 50 and (max(za, zb, 1)/rhof)**2 < 1e6:
        v = eig_double(za, zb, rhof)
        if v is not None: return funcs_from(tha, thb, rhof, *v)
    return funcs_from(tha, thb, rhof, *eig(mp.mpf(za), mp.mpf(zb), mp.mpf(rhof)))

def node(args):
    ia, ib, it = args
    tha, thb = np.exp(LTH_MIN + ia*(LTH_MAX - LTH_MIN)/(NTH - 1)), np.exp(LTH_MIN + ib*(LTH_MAX - LTH_MIN)/(NTH - 1))
    sc = np.sqrt(2*(tha/(1 + tha) + thb/(1 + thb)))
    if it == 0:   # zero drift: Richardson from two small drifts (even functions of the drift)
        f1 = point(tha, thb, 0.01*sc, force_mp=True); f2 = point(tha, thb, 0.02*sc, force_mp=True)
        return args, (4*f1 - f2)/3
    t = it*DT; y = t/(1 - t)
    return args, point(tha, thb, min(y*sc, RHO_MAX))

if __name__ == "__main__":
    jobs = [(ia, ib, it) for ia in range(NTH) for ib in range(ia, NTH) for it in range(NT)]
    tab = np.full((4, NTH, NTH, NT), np.nan)
    with mpc.Pool(8) as pool:
        for k, ((ia, ib, it), f) in enumerate(pool.imap_unordered(node, jobs, chunksize=8)):
            tab[:, ia, ib, it] = f
            tab[:, ib, ia, it] = f*np.array([1, 1, 1, -1])
            if k % 2000 == 0: print(k, len(jobs), flush=True)
    np.save("table.npy", tab)
    print("done; nan count", np.isnan(tab).sum(), "ranges", [(float(tab[k].min()), float(tab[k].max())) for k in range(4)])
