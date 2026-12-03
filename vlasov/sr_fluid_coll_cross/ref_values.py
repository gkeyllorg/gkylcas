# Reference pair matrices for the unit test, from the rapidity integrals (not from the table).
import numpy as np, mpmath as mp
from bb_eig import eig
from table_tools import pair_matrix
def fourvel(u): u = np.array(u, float); return np.concatenate(([np.sqrt(1 + u@u)], u))
cases = [(0.3, [0.4, -0.2, 0.1], 2.0, [-0.3, 0.5, 0.2]),
         (0.02, [0.05, 0.0, 0.1], 0.004, [-0.1, 0.02, 0.0]),
         (5.0, [1.5, 0.3, -0.8], 0.05, [0.2, -0.4, 0.6]),
         (1.0e-3, [0.9, 0.1, 0.0], 40.0, [-2.0, 0.5, 1.0])]
g = np.diag([-1.0, 1, 1, 1])
for tha, ua, thb, ub in cases:
    Ua, Ub = fourvel(ua), fourvel(ub); rho = np.arccosh(-(Ua@g@Ub))
    phi, lam0, lam1, l22 = eig(1/mp.mpf(tha), 1/mp.mpf(thb), mp.mpf(rho))
    L = pair_matrix(phi, lam0, lam1, l22, Ua, Ub)
    print(f"  {{{tha!r}, {{{', '.join(repr(float(v)) for v in ua)}}}, {thb!r}, {{{', '.join(repr(float(v)) for v in ub)}}},")
    print("   {" + ", ".join(f"{L[i, j]:.12e}" for i in range(4) for j in range(i, 4)) + "}},")
