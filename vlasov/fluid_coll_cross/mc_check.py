# Monte Carlo check of the pair matrix in the bisector frame: l^{nu mu} = E[W^{nu mu}(u,u')/(g g')],
# g, g' the rest-frame Lorentz factors of the sampled particles (proper densities 1).
import numpy as np, mpmath as mp
from bb_lmat import lmat
rng = np.random.default_rng(3)
def sample_mj(theta, n):
    out = np.empty((0, 3))
    while len(out) < n:
        m = 2*(n - len(out)) + 1000
        x = rng.random((m, 4))
        u = -theta*np.log(x[:, 0]*x[:, 1]*x[:, 2]); eta = u - theta*np.log(x[:, 3])
        u = u[eta*eta - u*u > 1]
        mu = 2*rng.random(len(u)) - 1; ph = 2*np.pi*rng.random(len(u)); st = np.sqrt(1 - mu*mu)
        out = np.vstack((out, np.column_stack((u*st*np.cos(ph), u*st*np.sin(ph), u*mu))))
    return out[:n]
def boost_x(u, rap):
    g = np.sqrt(1 + np.sum(u*u, axis=1)); c, s = np.cosh(rap), np.sinh(rap)
    return np.column_stack((c*g + s*u[:, 0], c*u[:, 0] + s*g, u[:, 1], u[:, 2])), g
for za, zb, rhof in [(2.0, 1.0, 1.0), (1.0, 4.0, 2.0)]:
    n = 6_000_000
    ua, ga = boost_x(sample_mj(1/za, n), +rhof/2); ub, gb = boost_x(sample_mj(1/zb, n), -rhof/2)
    r = ua[:, 0]*ub[:, 0] - np.sum(ua[:, 1:]*ub[:, 1:], axis=1); w2 = r*r - 1
    f = r*r/(w2**1.5*ga*gb)
    def comp(i, j):
        gij = (-1.0 if i == 0 else 1.0) if i == j else 0.0
        t = f*(w2*gij - ua[:, i]*ua[:, j] - ub[:, i]*ub[:, j] + r*(ua[:, i]*ub[:, j] + ub[:, i]*ua[:, j]))
        return t.mean(), t.std()/np.sqrt(n)
    ref = [float(v) for v in lmat(za, zb, rhof)]
    print(f"za={za} zb={zb} rho_f={rhof}")
    for name, (i, j), rv in [("l00", (0, 0), ref[0]), ("l01", (0, 1), ref[1]), ("l11", (1, 1), ref[2]), ("l22", (2, 2), ref[3]), ("l33", (3, 3), ref[3]), ("l02", (0, 2), 0.0), ("l12", (1, 2), 0.0)]:
        m, e = comp(i, j)
        print(f"   {name}: MC {m:+.5f} +- {e:.5f}   integral {rv:+.5f}   diff/sigma {(m - rv)/e:+.1f}")
