import math, collections

# Vogel model: seed n sits at radius sqrt(n) and angle 2*pi*f*n,
# where f is the divergence as a fraction of a full turn.
# For each f, find each seed's 6 nearest neighbours and record the index gap |i-j|.
# The most common gaps approximate the two parastichy numbers (a Fibonacci pair near the golden angle).

N = 300
PHI = (1 + 5 ** 0.5) / 2
G = 1 - 1 / PHI  # golden divergence as a fraction of a turn, about 0.381966

def contacts(f):
    P = [(math.sqrt(n) * math.cos(2 * math.pi * f * n),
          math.sqrt(n) * math.sin(2 * math.pi * f * n)) for n in range(N)]
    cnt = collections.Counter()
    total = 0
    for i in range(N // 4, 3 * N // 4):
        xi, yi = P[i]
        near = sorted(((P[j][0] - xi) ** 2 + (P[j][1] - yi) ** 2, abs(j - i))
                      for j in range(N) if j != i)[:6]
        for _, k in near:
            cnt[k] += 1
            total += 1
    top = cnt.most_common(2)
    pair = sorted(k for k, _ in top)
    share = sum(c for _, c in top) / total
    return pair, share

rows = ["divergence_fraction,pair_a,pair_b,share_explained"]
print("f        pair     share  note")
for step in range(-20, 21):
    f = G + step * 0.002
    pair, share = contacts(f)
    note = "golden" if step == 0 else ""
    print(f"{f:.4f}   {pair[0]:>3} {pair[1]:>3}   {share:.3f}  {note}")
    rows.append(f"{f:.6f},{pair[0]},{pair[1]},{share:.4f}")

print()
print("golden fraction:", round(G, 6), "(Fibonacci pairs expected, e.g. 13/21 or 21/34 at this N)")
emit("parastichy_scan.csv", "\n".join(rows) + "\n")
