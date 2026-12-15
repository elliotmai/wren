import math
import statistics

GOLDEN = math.pi * (3 - math.sqrt(5))  # golden angle, about 137.508 degrees


def spiral(n, angle, c=1.0):
    # Vogel model: point k sits at radius c*sqrt(k), turned k*angle
    return [(c * math.sqrt(k) * math.cos(k * angle),
             c * math.sqrt(k) * math.sin(k * angle)) for k in range(1, n + 1)]


def nn_dists(pts):
    out = []
    for i, (x, y) in enumerate(pts):
        best = float("inf")
        for j, (u, v) in enumerate(pts):
            if i != j:
                d = math.hypot(x - u, y - v)
                if d < best:
                    best = d
        out.append(best)
    return out


def summary(label, pts):
    d = nn_dists(pts)
    bulk = d[len(d) // 4:]  # skip the crowded center and check the outer bulk
    mean = statistics.mean(bulk)
    return (label, min(bulk), mean, max(bulk), statistics.pstdev(bulk) / mean)


def svg(pts):
    size = 600
    r = max(math.hypot(x, y) for x, y in pts) + 1
    s = size / (2 * r)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">' % (size, size),
             '<rect width="100%" height="100%" fill="#fbfaf6"/>']
    for k, (x, y) in enumerate(pts, start=1):
        cx = size / 2 + x * s
        cy = size / 2 + y * s
        parts.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="hsl(%d,70%%,45%%)"/>'
                     % (cx, cy, 2 + 3 * s * math.sqrt(k) / r, int((k * 137.508) % 360)))
    parts.append("</svg>")
    return "\n".join(parts)


def main():
    try:
        n = int(input().strip())
    except Exception:
        n = 300
    n = max(20, min(n, 600))  # keep the O(n^2) check quick

    rows = [
        summary("golden 137.508 deg", spiral(n, GOLDEN)),
        summary("half turn 180 deg", spiral(n, math.pi)),
        summary("third turn 120 deg", spiral(n, 2 * math.pi / 3)),
    ]
    print("n = %d points; nearest-neighbor distance over the outer 3/4" % n)
    print("%-20s %8s %8s %8s %8s" % ("angle", "min", "mean", "max", "cv"))
    for label, lo, mean, hi, cv in rows:
        print("%-20s %8.3f %8.3f %8.3f %8.3f" % (label, lo, mean, hi, cv))
    print("A low cv means evenly spaced packing; the golden row should show the lowest.")

    emit("golden_spiral.svg", svg(spiral(n, GOLDEN)))


main()
