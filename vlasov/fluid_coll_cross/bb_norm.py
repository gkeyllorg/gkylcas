# Reference forms of the table functions of the pair matrix (gen_table.py). Inputs Theta_a,
# Theta_b (= T/m c^2) and the relative rapidity rho_f; v = Theta/(1 + Theta), sig2 = v_a + v_b,
# drift scale sqrt(2 sig2). The forms are exact for cold beams, and at zero drift up to the
# tabulated factor:
#   frame:  tanh(2 rho_a) = q sinh(2 rho_f)/(1 + q cosh(2 rho_f)), q = v_a/v_b (rho_b: 1/q)
#   N2   = r^2/sqrt(w^2 + c2^2),  c2 = (3/2) sqrt(pi/2) sqrt(sig2)
#   lam1 = N2/(1 + w^2/(2 (v_a cosh^2 rho_b + v_b cosh^2 rho_a)))
#   lam0 = N2 2 (v_a sinh^2 rho_b + v_b sinh^2 rho_a)/w^2 (1 + 0.5/(1 + y^2))
# table_funcs forms F0 = ln(lam0/lam0_ref), F1 = ln(lam1/lam1_ref), F2 = ln(l22/N2) and
# F3 = logit(phi) - logit(phi_ref) for the scan below; gen_table.py tabulates F1 in another form.
import numpy as np

def sinhc(x):  return np.where(np.abs(x) < 1e-4, 1 + x*x/6, np.sinh(x)/np.where(x == 0, 1, x))
def atanhc(x): return np.where(np.abs(x) < 1e-4, 1 + x*x/3, np.arctanh(x)/np.where(x == 0, 1, x))

def reference(tha, thb, rhof):
    va, vb = tha/(1 + tha), thb/(1 + thb); sig2 = va + vb
    y = rhof/np.sqrt(2*sig2)
    S, C = np.sinh(2*rhof), np.cosh(2*rhof); r, w = np.cosh(rhof), np.sinh(rhof)
    # rho_a/rho_f and rho_b/rho_f, regular at rho_f = 0
    xa = va*S/(vb + va*C); xb = vb*S/(va + vb*C)
    fa = atanhc(xa)*va/(vb + va*C)*sinhc(2*rhof); fb = atanhc(xb)*vb/(va + vb*C)*sinhc(2*rhof)
    ra, rb = fa*rhof, fb*rhof
    c2 = 1.5*np.sqrt(np.pi/2)*np.sqrt(sig2)
    N2 = r*r/np.sqrt(w*w + c2*c2)
    lam1 = N2/(1 + w*w/(2*(va*np.cosh(rb)**2 + vb*np.cosh(ra)**2)))
    # 2 (va sinh^2 rb + vb sinh^2 ra)/w^2, regular at rho_f = 0
    sr = (rhof/np.where(w == 0, 1, w))**2 if np.all(w != 0) else 1.0
    lam0 = N2*2*(va*(sinhc(rb)*fb)**2 + vb*(sinhc(ra)*fa)**2)/sinhc(rhof)**2*(1 + 0.5/(1 + y*y))
    return dict(y=y, fa=fa, fb=fb, N2=N2, lam1=lam1, lam0=lam0)

def table_funcs(tha, thb, rhof, phi, lam0, lam1, l22):
    ref = reference(tha, thb, rhof)
    return (np.log(lam0/ref['lam0']), np.log(lam1/ref['lam1']), np.log(l22/ref['N2']),
            np.log(phi/(1 - phi)) - np.log(ref['fa']/ref['fb']))

def job(a):
    import mpmath as mp
    from bb_eig import eig
    tha, thb, rhof = a
    return a, eig(1/mp.mpf(tha), 1/mp.mpf(thb), mp.mpf(rhof))

if __name__ == "__main__":
    import multiprocessing as mpc, mpmath as mp
    from bb_eig import eig
    cases = {}
    ths = [1e-6, 1e-4, 1e-2, 0.3, 10.0, 1e3, 1e4]
    jobs = []
    for i, a in enumerate(ths):
        for b in ths[i:]:
            sc = np.sqrt(2*(a/(1+a) + b/(1+b)))
            for y in [0.03, 0.3, 1.0, 3.0, 30.0]:
                if y*sc <= 12: jobs.append((a, b, y*sc))
            for rho in [0.5, 6.0, 12.0]:
                jobs.append((a, b, rho))
    with mpc.Pool(8) as pool: res = pool.map(job, jobs, chunksize=2)
    F = np.array([table_funcs(a, b, r, *v) for (a, b, r), v in res]); J = np.array(jobs)
    print("range of F0..F3 over", len(jobs), "points:", [f"[{F[:,k].min():+.3f}, {F[:,k].max():+.3f}]" for k in range(4)])
    def show(tag, sel):
        for (a, b, r), f in zip(J[sel], F[sel]):
            print(f"  {tag} Ta={a:g} Tb={b:g} rho={r:.4g} y={r/np.sqrt(2*(a/(1+a)+b/(1+b))):.3g}: " + " ".join(f"{v:+.4f}" for v in f))
    for yv in (0.3, 3.0):
        show("cold", [k for k, (a, b, r) in enumerate(jobs) if max(a, b) <= 1e-4 and abs(r/np.sqrt(2*(a/(1+a)+b/(1+b))) - yv) < 1e-9])
    show("cold rho=2", [k for k, (a, b, r) in enumerate(jobs) if max(a, b) <= 1e-2 and r == 2.0])
    show("hot", [k for k, (a, b, r) in enumerate(jobs) if min(a, b) >= 1e2 and r in (0.5, 6.0)])
    show("mixed", [k for k, (a, b, r) in enumerate(jobs) if a <= 1e-4 and b in (1.0, 1e3, 1e4) and r in (0.5, 6.0)])
    np.save("scan_norm.npy", np.column_stack((J, F)))
