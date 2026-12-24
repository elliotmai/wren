import math

PHI = (1 + 5 ** 0.5) / 2
FIB = {1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233}

def place(alpha, n):
    # Vogel/phyllotaxis: point i at radius sqrt(i), angle 2*pi*alpha*i
    return [(math.sqrt(i) * math.cos(2 * math.pi * alpha * i),
             math.sqrt(i) * math.sin(2 * math.pi * alpha * i)) for i in range(n)]

def mutual_knn_pairs(pts, k=6):
    n = len(pts)
    knn = []
    for i, (x, y) in enumerate(pts):
        d = sorted((((x - u) ** 2 + (y - v) ** 2), j) for j, (u, v) in enumerate(pts) if j != i)
        knn.append({j for _, j in d[:k]})
    pairs = set()
    for i in range(n):
        for j in knn[i]:
            if i in knn[j]:
                pairs.add((min(i, j), max(i, j)))
    return pairs

def summarize(label, alpha, n=400):
    pairs = mutual_knn_pairs(place(alpha, n))
    fib = sum(1 for i, j in pairs if (j - i) in FIB)
    return f"{label}: pairs={len(pairs)} fib_gap={fib}"

golden_alpha = 1 / PHI ** 2   # golden angle as a turn fraction (~137.508 deg)
approx_alpha = 89 / 233       # rational approximant of the same turn fraction

print(summarize("golden", golden_alpha) + "; " + summarize("89/233", approx_alpha))
