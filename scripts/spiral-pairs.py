import math

def points(frac, n):
    # Vogel/sunflower layout: point i at radius sqrt(i), angle i * (frac turn)
    a = frac * 2 * math.pi
    return [(math.sqrt(i) * math.cos(i * a), math.sqrt(i) * math.sin(i * a)) for i in range(n)]

def neighbor_links(P, k=6):
    # For each point, link to its k nearest neighbors; record the index gap
    # (mod n, folded to the smaller side). Gaps that dominate are the visible spiral pairs.
    n = len(P)
    cnt = {}
    for i, (x, y) in enumerate(P):
        near = sorted(((x - u) ** 2 + (y - v) ** 2, j) for j, (u, v) in enumerate(P) if j != i)[:k]
        for _, j in near:
            gap = (j - i) % n
            gap = min(gap, n - gap)
            cnt[gap] = cnt.get(gap, 0) + 1
    return cnt

def main():
    n = 300
    golden = (3 - math.sqrt(5)) / 2
    sets = [
        ("exact golden angle", golden),
        ("34/89 near-golden", 34 / 89),
        ("21/55 near-golden", 21 / 55),
        ("8/21 near-golden", 8 / 21),
    ]
    lines = []
    for name, frac in sets:
        cnt = neighbor_links(points(frac, n))
        top = sorted(cnt.items(), key=lambda kv: -kv[1])[:5]
        # distinct gaps that carry at least 2% of all links = visible spiral pairs
        total = sum(cnt.values())
        visible = sorted(g for g, c in cnt.items() if c >= 0.02 * total)
        lines.append(f"{name}: visible gaps {visible} (count {len(visible)}); top {top}")
    text = "\n".join(lines)
    print(text)
    emit("spiral_pairs_summary.txt", text + "\n")

main()
