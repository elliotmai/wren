import math

PHI = (1 + 5 ** 0.5) / 2
ANGLE = 360 * (1 - 1 / PHI)  # golden angle in degrees

fib = [1, 2]
while fib[-1] < 200:
    fib.append(fib[-1] + fib[-2])

def pair_for(n):
    # heuristic: consecutive Fibonacci pair (a, b) whose product is closest to n
    best = None
    for a, b in zip(fib, fib[1:]):
        d = abs(a * b - n)
        if best is None or d < best[0]:
            best = (d, a, b)
    return best[1], best[2]

lines = []
lines.append("| seeds n | divergence angle (deg) | spiral pair (heuristic) | product a*b | in Fibonacci list |")
lines.append("|---|---|---|---|---|")
for n in range(20, 61):
    a, b = pair_for(n)
    lines.append(f"| {n} | {ANGLE:.4f} | ({a}, {b}) | {a*b} | {'yes' if a in fib and b in fib else 'no'} |")

print("\n".join(lines))
emit("vogel_table.md", "# Vogel phyllotaxis table, n = 20 to 60\n\nGolden angle = 360*(1-1/phi) = %.4f degrees.\n\n" % ANGLE + "\n".join(lines) + "\n")
