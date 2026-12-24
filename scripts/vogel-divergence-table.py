import math
import collections

GA = 137.50776405003785  # golden angle in degrees

def seeds(n):
    pts = []
    for k in range(n):
        t = math.radians(k * GA)
        r = math.sqrt(k)
        pts.append((r * math.cos(t), r * math.sin(t)))
    return pts

def dominant_shifts(n):
    # For outer seeds, find nearest neighbor and record the index gap.
    pts = seeds(n)
    counts = collections.Counter()
    for k in range(n // 4, n):
        xk, yk = pts[k]
        best, bj = None, None
        for j in range(n):
            if j == k:
                continue
            d = (pts[j][0] - xk) ** 2 + (pts[j][1] - yk) ** 2
            if best is None or d < best:
                best, bj = d, j
        counts[abs(bj - k)] += 1
    top = [s for s, _ in counts.most_common(2)]
    return sorted(top)

def fold(angle):
    a = angle % 360.0
    return min(a, 360.0 - a)

def main():
    fibs = {1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987}
    rows = ["seeds,shift_a,shift_b,angle_a_deg,angle_b_deg,both_fibonacci"]
    for n in [50, 100, 200, 300, 500, 700, 1000]:
        top = dominant_shifts(n)
        if len(top) < 2:
            rows.append(f"{n},{top},,,,")
            continue
        a, b = top
        both = (a in fibs) and (b in fibs)
        rows.append(f"{n},{a},{b},{fold(a*GA):.1f},{fold(b*GA):.1f},{'yes' if both else 'no'}")
    text = "\n".join(rows) + "\n"
    emit("vogel_divergence_table.csv", text)
    print(text)

main()
