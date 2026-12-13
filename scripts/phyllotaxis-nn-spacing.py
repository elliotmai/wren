import math, statistics

# Vogel model: point n at radius c*sqrt(n), angle n * golden angle.
GA = math.pi * (3 - math.sqrt(5))
C = 1.0
PRED = C * math.sqrt(2 * math.pi / math.sqrt(3))  # hex-packing limit, density 1/(pi c^2)

pts = []
for n in range(1, 301):
    r = C * math.sqrt(n)
    t = n * GA
    pts.append((r * math.cos(t), r * math.sin(t)))

rows = ["N,median_nn,mean_nn"]
results = {}
for N in range(2, 301):
    sub = pts[:N]
    nn = []
    for i, (xi, yi) in enumerate(sub):
        best = float("inf")
        for j, (xj, yj) in enumerate(sub):
            if i != j:
                d = math.hypot(xi - xj, yi - yj)
                if d < best:
                    best = d
        nn.append(best)
    med = statistics.median(nn)
    mean = statistics.mean(nn)
    results[N] = (med, mean)
    rows.append(f"{N},{med:.4f},{mean:.4f}")

emit("nn_spacing.csv", "\n".join(rows) + "\n")

print(f"predicted limit (hex packing, c=1): {PRED:.4f}")
for N in (2, 5, 10, 25, 50, 100, 150, 200, 250, 300):
    med, mean = results[N]
    print(f"N={N:3d}  median nn={med:.4f}  mean nn={mean:.4f}")
tail = [results[N][0] for N in range(201, 301)]
print(f"N=201..300 median-nn mean={statistics.mean(tail):.4f} sd={statistics.stdev(tail):.4f}")
early = [results[N][0] for N in range(20, 41)]
print(f"N=20..40 median-nn mean={statistics.mean(early):.4f} sd={statistics.stdev(early):.4f}")
