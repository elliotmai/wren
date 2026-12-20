TARGET = 137.5


def fib_table(n_terms=16):
    # Rows are the Fibonacci fractions F_k / F_(k+2) of a full turn.
    f = [1, 1]
    while len(f) < n_terms:
        f.append(f[-1] + f[-2])
    rows = []
    for k in range(1, n_terms - 1):
        p, q = f[k - 1], f[k + 1]
        rows.append((k, p, q, 360.0 * p / q))
    return rows


def main():
    rows = fib_table()
    best = min(abs(r[3] - TARGET) for r in rows)
    chosen = sorted(rows, key=lambda r: abs(r[3] - TARGET))[:3]
    chosen.sort(key=lambda r: r[0])
    print("k  parastichy   angle(deg)   distance-from-137.5")
    for k, p, q, angle in chosen:
        mark = "  <- closest" if abs(angle - TARGET) == best else ""
        print(f"{k:<2} {p}/{q:<9} {angle:>10.4f}   {abs(angle - TARGET):.4f}{mark}")


main()
