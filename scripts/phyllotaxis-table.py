import math

# Sunflower phyllotaxis: every row is computed here, not copied from a source.
phi = (1 + 5 ** 0.5) / 2
golden_angle = 360 * (1 - 1 / phi)  # about 137.5078 degrees

fib = [1, 1]
while len(fib) < 14:
    fib.append(fib[-1] + fib[-2])

rows = ["pair,a,b,seeds_a_x_b,head_radius_in_seed_spacings,divergence_deg,gap_to_golden_deg,status"]
for i in range(1, len(fib) - 1):
    a, b = fib[i], fib[i + 1]
    seeds = a * b
    radius = math.sqrt(seeds)  # seed n sits at radius sqrt(n) in seed-spacing units
    divergence = 360 * (1 - a / b)  # approaches the golden angle as a/b -> 1/phi
    gap = divergence - golden_angle
    rows.append("F(%d)+F(%d),%d,%d,%d,%.3f,%.3f,%.4f,computed" % (i, i + 1, a, b, seeds, radius, divergence, gap))

print("\n".join(rows))
emit("phyllotaxis_table.csv", "\n".join(rows) + "\n")
