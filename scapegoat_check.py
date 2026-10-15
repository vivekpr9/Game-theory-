"""Brute-force check of the scapegoating signalling game (see scapegoating_signalling.md).

Enumerates pure-strategy PBE on a grid of signals and applies the Cho-Kreps
Intuitive Criterion.
"""
import numpy as np

B, k, lamD = 10.0, 1.0, 4.0
c = {"I": k, "G": k + lamD}
GRID = np.round(np.arange(0, 12.0001, 0.05), 4)
FINE = np.arange(0, 12.0001, 0.001)  # finer grid for IC deviations


def U(s, mu, t):
    return B * mu - c[t] * s


def pbe(pi):
    """Pure PBE (s_I, s_G) supported by pessimistic off-path beliefs mu=0."""
    out = []
    for sI in GRID:
        for sG in GRID:
            mu = {sI: 1.0, sG: 0.0} if sI != sG else {sI: pi}
            eq = {"I": U(sI, mu[sI], "I"), "G": U(sG, mu[sG], "G")}
            # best deviation for each type gets mu = 0 (or the on-path mu)
            ok = all(eq[t] >= max(U(s, mu.get(s, 0.0), t) for s in GRID) - 1e-9 for t in "IG")
            if ok:
                out.append((sI, sG, eq))
    return out


def survives_ic(eq):
    """Intuitive Criterion: no off-path s' dominated for G but profitable for I."""
    for s in FINE:
        G_dominated = U(s, 1.0, "G") < eq["G"] - 1e-9
        if G_dominated and U(s, 1.0, "I") > eq["I"] + 1e-9:
            return False
    return True


for pi in (0.5, 0.9):
    eqs = pbe(pi)
    sep = [e for e in eqs if e[0] != e[1]]
    pool = [e for e in eqs if e[0] == e[1]]
    ic = [e for e in eqs if survives_ic(e[2])]
    print(f"pi={pi}: separating s_I in [{min(e[0] for e in sep)}, {max(e[0] for e in sep)}], "
          f"pooling s in [{min(e[0] for e in pool)}, {max(e[0] for e in pool)}]")
    for sI, sG, eq in ic:
        print(f"  IC survivor: s_I={sI}, s_G={sG}, U_I={eq['I']:.2f}, U_G={eq['G']:.2f}")
    print(f"  pooling at 0 would give U_I=U_G={B*pi:.2f}  (trap if pi > {lamD/(k+lamD):.2f})")
