import math

# Compares mode degeneracy on a square plate (sin-sin modes, Kirchhoff plate
# with simply supported edges: frequency ~ m^2 + n^2) against a circular plate
# (membrane-style Bessel model: frequency ~ j_{n,k}^2, with j_{n,k} the k-th
# positive zero of J_n). The circular case is a stand-in: the true clamped or
# free plate uses a different characteristic equation.

def bessel_j(n, x):
    s = 0.0
    for k in range(60):
        s += (-1) ** k / (math.factorial(k) * math.factorial(n + k)) * (x / 2) ** (2 * k + n)
    return s

def bessel_zeros(n, kmax, xmax=20.0):
    out = []
    step = 0.02
    x = step
    f = bessel_j(n, x)
    while x < xmax and len(out) < kmax:
        x2 = x + step
        f2 = bessel_j(n, x2)
        if f * f2 < 0:
            lo, hi = x, x2
            for _ in range(60):
                mid = (lo + hi) / 2
                if bessel_j(n, lo) * bessel_j(n, mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            out.append((lo + hi) / 2)
        x, f = x2, f2
    return out

def square_levels(N):
    items = [(m * m + n * n, (m, n)) for m in range(1, N + 1) for n in range(1, N + 1)]
    items.sort()
    groups = {}
    for v, mode in items:
        groups.setdefault(v, []).append(mode)
    return groups

def circular_levels(nmax, kmax, tol=1e-6):
    items = []
    for n in range(0, nmax + 1):
        for k, z in enumerate(bessel_zeros(n, kmax), start=1):
            items.append((z * z, (n, k)))
    items.sort()
    groups = []
    for v, mode in items:
        if groups and abs(groups[-1][0] - v) < tol:
            groups[-1][1].append(mode)
        else:
            groups.append([v, [mode]])
    return groups

def main():
    try:
        N = int(input().strip())
    except Exception:
        N = 5
    lines = []
    lines.append("SQUARE PLATE (simply supported, freq ~ m^2+n^2), modes up to %d" % N)
    sq = square_levels(N)
    sq_states = 0
    for v in sorted(sq):
        modes = sq[v]
        classes = sorted(set(tuple(sorted(m)) for m in modes))
        states = len(modes)
        sq_states += states
        kind = "accidental" if len(classes) > 1 else "symmetry-forced"
        if len(modes) > 1 and len(classes) == 1 and modes[0][0] == modes[0][1]:
            kind = "single"
        if len(modes) == 1:
            kind = "single"
        lines.append("  value %3d  states %d  %-16s %s" % (v, states, kind, " ".join("(%d,%d)" % m for m in modes)))
    lines.append("  distinct levels: %d, total states: %d" % (len(sq), sq_states))
    lines.append("")
    lines.append("CIRCULAR PLATE (membrane-style, freq ~ j_{n,k}^2), n<=%d, k<=3" % N)
    circ = circular_levels(N, 3)
    circ_states = 0
    for v, modes in circ:
        states = sum(1 if n == 0 else 2 for n, k in modes)
        circ_states += states
        ns = sorted(set(n for n, k in modes))
        kind = "accidental" if len(ns) > 1 else ("single" if ns == [0] and len(modes) == 1 else "rotation-pair")
        lines.append("  value %9.4f  states %d  %-14s %s" % (v, states, kind, " ".join("(n=%d,k=%d)" % m for m in modes)))
    lines.append("  distinct levels: %d, total states: %d" % (len(circ), circ_states))
    lines.append("")
    lines.append("READING: square degeneracies are exact integers, so accidental ties (e.g. 1^2+7^2 = 5^2+5^2)")
    lines.append("show up as exact matches. Circular ties need Bessel zeros to match, so they are rare;")
    lines.append("an n=0 mode is singly degenerate, every n>=1 mode comes as a cos/sin rotation pair.")
    report = "\n".join(lines)
    print(report)
    emit("chladni_compare.txt", report)

main()
