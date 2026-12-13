import math

# Vogel model: point n sits at radius sqrt(n) and angle n * golden angle.
GA = math.pi * (3 - math.sqrt(5))
pts = []
for n in range(1, 301):
    r = math.sqrt(n)
    t = n * GA
    pts.append((r * math.cos(t), r * math.sin(t)))

rows = []
for N in range(2, 301):
    P = pts[:N]
    d = []
    for i, (x, y) in enumerate(P):
        best = min(math.hypot(x - u, y - v) for j, (u, v) in enumerate(P) if j != i)
        d.append(best)
    m = sum(d) / N
    sd = math.sqrt(sum((a - m) ** 2 for a in d) / N)
    rows.append((N, m, sd))

csv_lines = ["n,mean_nn,sd_nn"] + ["%d,%.5f,%.5f" % r for r in rows]
emit("nn_spacing.csv", "\n".join(csv_lines) + "\n")

print("n  mean_nn  sd_nn")
for N, m, sd in rows:
    if N in (2, 5, 10, 25, 50, 100, 150, 200, 250, 300):
        print("%d  %.4f  %.4f" % (N, m, sd))

def window(a, b):
    sub = [m for N, m, _ in rows if a <= N <= b]
    return sum(sub) / len(sub)

for a, b in [(2, 30), (31, 100), (101, 200), (201, 300)]:
    print("window %d-%d mean of mean_nn: %.4f" % (a, b, window(a, b)))
print("poisson-like reference 0.5*sqrt(pi) = %.4f" % (0.5 * math.sqrt(math.pi)))
print("range of mean_nn over n=201-300: %.4f" % (max(m for N, m, _ in rows if N > 200) - min(m for N, m, _ in rows if N > 200)))
