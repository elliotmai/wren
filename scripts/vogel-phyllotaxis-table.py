import math

# Vogel model: seed i sits at angle i * GOLDEN_ANGLE, radius c * sqrt(i).
# Visible spirals (parastichies) come in Fibonacci pairs (a, b).
# A pair of consecutive Fibonacci numbers (a, b), a < b, implies a
# divergence angle of 360 * a / (a + b), which tends to the golden angle.
# Heuristic used here: for n seeds, pick the consecutive pair whose
# product a*b is closest to n.

GOLDEN_ANGLE = 360 * (1 - 1 / ((1 + 5 ** 0.5) / 2))  # about 137.5077640500378

fib = [1, 2]
while fib[-1] < 10 ** 6:
    fib.append(fib[-1] + fib[-2])
pairs = list(zip(fib[:-1], fib[1:]))


def best_pair(n):
    return min(pairs, key=lambda p: (abs(p[0] * p[1] - n), p[1]))


rows = ["n_seeds,spiral_a,spiral_b,product,ratio_b_over_a,divergence_deg,deviation_from_golden_deg"]
seed_counts = list(range(10, 401, 10)) + [500, 610, 750, 987, 1000, 1597, 2000]
for n in seed_counts:
    a, b = best_pair(n)
    div = 360 * a / (a + b)
    rows.append(
        f"{n},{a},{b},{a*b},{b/a:.5f},{div:.4f},{div-GOLDEN_ANGLE:+.4f}"
    )

table = "\n".join(rows) + "\n"
print(table)
emit("vogel_table.csv", table)
