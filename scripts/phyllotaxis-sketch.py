import math

# Golden angle packing: point i sits at angle i*137.508 deg, radius c*sqrt(i).
# Reads an optional integer n from stdin (default 500).
raw = input().strip()
try:
    n = int(raw)
except ValueError:
    n = 500
n = max(10, min(n, 3000))

ANGLE = 137.508
GOLDEN = 360 / ((1 + 5 ** 0.5) / 2) ** 2  # 137.50776...
c = 10.0
pts = []
for i in range(1, n + 1):
    t = math.radians(ANGLE * i)
    r = c * math.sqrt(i)
    pts.append((r * math.cos(t), r * math.sin(t)))

def nn(p, others):
    return min(math.hypot(p[0] - q[0], p[1] - q[1]) for q in others if q is not p)

sample = pts[::max(1, n // 150)]
d = [nn(p, pts) for p in sample]
mean_nn = sum(d) / len(d)
spread = (max(d) - min(d)) / mean_nn

# Arm peaks: histogram of angles (5 deg bins) for points in the outer 40%.
R = c * math.sqrt(n)
bins = [0] * 72
for i in range(1, n + 1):
    ang = (ANGLE * i) % 360
    r = c * math.sqrt(i)
    if r > 0.6 * R:
        bins[int(ang // 5) % 72] += 1
peaks = sum(
    1 for k in range(72)
    if bins[k] > 0 and bins[k] >= bins[k - 1] and bins[k] > bins[(k + 1) % 72]
)

size = 600
half = size / 2
scale = (half - 10) / R
cells = []
for x, y in pts:
    cells.append(
        '<circle cx="%.2f" cy="%.2f" r="2" fill="#2a6f5e"/>'
        % (half + x * scale, half - y * scale)
    )
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">'
    '<rect width="100%%" height="100%%" fill="#fbfaf5"/>%s</svg>'
    % (size, size, "".join(cells))
)

print("points: %d" % n)
print("angle used: %.3f deg, golden angle: %.5f deg, diff: %.5f" % (ANGLE, GOLDEN, ANGLE - GOLDEN))
print("mean nearest-neighbour spacing (sampled): %.2f" % mean_nn)
print("spacing spread (max-min)/mean: %.2f" % spread)
print("arm peaks seen in outer band: %d" % peaks)
emit("phyllotaxis.svg", svg)
emit("phyllotaxis-notes.txt", "\n".join([
    "Golden-angle packing sketch. Point i at angle i*137.508 deg, radius 10*sqrt(i).",
    "137.508 differs from the golden angle by about 0.0002 deg, so the pattern slowly drifts.",
    "Arm peaks in the outer band: %d (parastichy counts in real plants are Fibonacci numbers)." % peaks,
    "mean nearest-neighbour spacing: %.2f, spread: %.2f" % (mean_nn, spread),
]))
