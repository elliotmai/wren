import math
from collections import Counter

# Sunflower (Vogel) packing: floret i sits at radius sqrt(i), angle i * golden angle.
# For each floret, its 6 nearest neighbors are contacts; the index gap |j - i| of a
# contact is the parastichy number of the spiral family that contact lies on.
# Compare the two most common gaps with a heuristic prediction: the consecutive
# Fibonacci pair (F_k, F_k+1) that brackets sqrt(n).

G = math.pi * (3 - math.sqrt(5))
FIBS = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377]


def pts(n):
    return [(math.sqrt(i) * math.cos(i * G), math.sqrt(i) * math.sin(i * G)) for i in range(n)]


def contact_gaps(n, k=6):
    P = pts(n)
    hist = Counter()
    for i, (x, y) in enumerate(P):
        near = sorted(((x - u) ** 2 + (y - v) ** 2, j) for j, (u, v) in enumerate(P) if j != i)[:k]
        for _, j in near:
            hist[abs(j - i)] += 1
    return hist


def predicted(n):
    r = math.sqrt(n)
    for a, b in zip(FIBS, FIBS[1:]):
        if a <= r < b:
            return (a, b)
    return None


def svg(n):
    P = pts(n)
    R = max(math.hypot(x, y) for x, y in P) + 1
    body = "".join(
        '<circle cx="%.3f" cy="%.3f" r="0.42"/>' % (x, -y) for x, y in P
    )
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%.2f %.2f %.2f %.2f" '
            'width="600" height="600"><g fill="#8aa" stroke="#222" stroke-width="0.05">%s</g></svg>'
            % (-R, -R, 2 * R, 2 * R, body))


lines = []
try:
    while True:
        lines.append(input())
except EOFError:
    pass

ns = []
for line in lines:
    for tok in line.replace(",", " ").split():
        if tok.isdigit():
            ns.append(int(tok))

for n in ns[:6]:
    if n < 8 or n > 400:
        print("n=%d skipped (use 8..400)" % n)
        continue
    hist = contact_gaps(n)
    top = sorted(g for g, _ in hist.most_common(2))
    pred = predicted(n)
    match = "match" if pred and tuple(top) == pred else "differs"
    print("n=%d observed=%s predicted=%s %s" % (n, top, pred, match))
    if n in (34, 55, 89):
        emit("floret_%d.svg" % n, svg(n))
