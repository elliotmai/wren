import math

# Sunflower-head model: seed n sits at angle n*theta and radius sqrt(n).
# Compare the golden angle with the Fibonacci-ratio approximations.
N = 600
golden = 180 * (3 - math.sqrt(5))          # 137.5077...
fr = lambda p, q: 360 * (1 - p / q)        # divergence angle for the ratio p/q turn
cases = [
    ("golden 137.508", golden, "limit of F ratios"),
    ("21/34 turn", fr(21, 34), "F(8)/F(9)"),
    ("55/89 turn", fr(55, 89), "F(10)/F(11)"),
    ("137.0 (off)", 137.0, "drifts fast"),
]

def panel(theta, ox, oy, scale):
    out = []
    for n in range(N):
        a = math.radians(theta * n)
        r = scale * math.sqrt(n)
        x = ox + r * math.cos(a)
        y = oy + r * math.sin(a)
        out.append('<circle cx="%.1f" cy="%.1f" r="2.2" fill="hsl(%d,70%%,45%%)"/>'
                   % (x, y, (n * 137) % 360))
    return "".join(out)

W, H = 260, 260
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">' % (W * len(cases), H)]
svg.append('<rect width="100%" height="100%" fill="#fbf8f0"/>')
report = []
for i, (label, th, note) in enumerate(cases):
    ox = i * W + W / 2
    oy = H / 2
    svg.append(panel(th, ox, oy, 7.0))
    svg.append('<text x="%d" y="18" font-size="13" font-family="sans-serif">%s</text>' % (i * W + 8, label))
    # Rough break estimate: the head stays readable while accumulated drift
    # n*err stays under one 34-spiral sector (360/34 degrees).
    err = abs(((th - golden) + 180) % 360 - 180)
    if err == 0:
        brk = "none in range"
    else:
        brk = "~%d seeds" % int((360 / 34.0) / err)
    report.append("%-16s theta=%.4f  err_vs_golden=%.4f deg  break~%s  (%s)" % (label, th, err, brk, note))
svg.append("</svg>")

emit("phyllotaxis_strips.svg", "\n".join(svg))
print("\n".join(report))
