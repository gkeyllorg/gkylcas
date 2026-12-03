# Eigen-frame representation of the pair matrix: the boost in the plane of the two four-velocities
# that diagonalizes the in-plane block. Returns (phi, lam0, lam1, l22): phi = rapidity of U_a from
# the eigen-frame as a fraction of rho_f (1 - phi for U_b), lam0 the time-time and lam1 the
# longitudinal eigenvalue, l22 the transverse component. High precision (mpmath).
import mpmath as mp
from bb_lmat import lmat

def thermal_rapidity(za, zb):
    za, zb = mp.mpf(za), mp.mpf(zb); s0, p = za + zb, za*zb
    return mp.acosh(1 + (2*s0 + 1)/(2*p))

def eig(za, zb, rhof, dps=None):
    dps = dps or int(26 + 2*mp.log10(1 + max(za, zb)) + 3*mp.log10(1 + 1/mp.mpf(rhof)) + 0.9*float(rhof))
    old = mp.mp.dps; mp.mp.dps = dps
    try:
        l00, l01, l11, l22 = lmat(za, zb, rhof, deg=16)
        eta = mp.atanh(2*l01/(l00 + l11))/2          # boost from the bisector frame
        ch, sh = mp.cosh(eta), mp.sinh(eta)
        lam0 = ch*ch*l00 - 2*ch*sh*l01 + sh*sh*l11
        lam1 = sh*sh*l00 - 2*ch*sh*l01 + ch*ch*l11
        phi = (mp.mpf(rhof)/2 - eta)/mp.mpf(rhof)
        return float(phi), float(lam0), float(lam1), float(l22)
    finally:
        mp.mp.dps = old

def _job(args):
    tha, thb, y = args
    za, zb = 1/mp.mpf(tha), 1/mp.mpf(thb)
    rhof = min(y*thermal_rapidity(za, zb), mp.mpf(12))
    return args, float(rhof), eig(za, zb, rhof)

if __name__ == "__main__":
    import multiprocessing as mpc, numpy as np, sys
    ths = [1e-6, 1e-3, 3e-2, 0.3, 3.0, 1e2]
    ys = [0.02, 0.2, 0.6, 1.5, 4.0, 12.0]
    jobs = [(a, b, y) for i, a in enumerate(ths) for b in ths[i:] for y in ys]
    with mpc.Pool(8) as pool:
        res = pool.map(_job, jobs, chunksize=2)
    cur = None
    for (tha, thb, y), rhof, (phi, lam0, lam1, l22) in res:
        if (tha, thb) != cur:
            cur = (tha, thb); print(f"Theta_a={tha:g} Theta_b={thb:g}   [y: rho_f | logit(phi)-ln(Ta/Tb), ln lam0/N0, psi/ln(1+y^2), ln l22/N2]")
        va, vb = tha/(1 + tha), thb/(1 + thb); sg = va + vb
        rf, wf = np.cosh(rhof), np.sinh(rhof)
        Na = (2/3)*np.sqrt(2/np.pi)/np.sqrt(sg)
        N2 = rf*rf/np.sqrt(wf*wf + 1/Na**2)
        N0 = va*vb/sg*N2*(2 + 1/(1 + y*y))
        lg = np.log(phi/(1 - phi)) - np.log(tha/thb) if 0 < phi < 1 else float('nan')
        print(f"   y={y:5.2f}: {rhof:8.4f} | {lg:+9.4f} {np.log(lam0/N0):+8.4f} {np.log(l22/lam1)/np.log1p(y*y):+8.4f} {np.log(l22/N2):+8.4f}   (phi {phi:.3e})")
