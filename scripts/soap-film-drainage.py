import math

# Thinning law (Reynolds-type, no capillary pressure term):
#   dh/dt = -C * h^3
# Integrated exactly this gives h(t) = (h0^-2 + 2*C*t)^(-1/2),
# so at late times h ~ t^(-1/2). Here we integrate with explicit Euler,
# compare with the exact form, and fit the log-log slope.

def simulate(h0, C, dt, t_end):
    n = int(round(t_end / dt))
    stride = max(1, n // 400)
    h, t = h0, 0.0
    pts = []
    for i in range(n + 1):
        if i % stride == 0:
            pts.append((t, h))
        h += -C * h**3 * dt
        t += dt
    return pts

def exact(h0, C, t):
    return (h0**-2 + 2 * C * t) ** -0.5

def slope(xs, ys):
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den

h0, C = 10.0, 0.5          # film thickness (arbitrary units), rate constant
t_end, dt = 100.0, 0.001
pts = simulate(h0, C, dt, t_end)

print("   t        h_euler    h_exact    rel.err")
for t, h in pts[::len(pts)//10]:
    if t == 0:
        continue
    e = exact(h0, C, t)
    print(f"{t:7.2f}  {h:9.5f}  {e:9.5f}  {abs(h-e)/e:8.2e}")

late = [(t, h) for t, h in pts if t >= 0.1 * t_end and t > 0]
s = slope([math.log10(t) for t, _ in late], [math.log10(h) for _, h in late])
print(f"\nlate-time log-log slope of h vs t (t >= 10): {s:.4f}  (law predicts -0.5)")

# Early times: h is still near h0, so the slope is close to zero.
early = [(t, h) for t, h in pts if 0 < t <= 1.0]
s_early = slope([math.log10(t) for t, _ in early], [math.log10(h) for _, h in early])
print(f"early-time slope (t <= 1): {s_early:.4f}")

# Plot: log10 h against log10 t, with the exact curve as a line.
W, H, pad = 480, 360, 50
xs = [math.log10(t) for t, _ in pts if t > 0]
ys = [math.log10(h) for t, h in pts if t > 0]
x0, x1 = min(xs), max(xs)
y0, y1 = min(ys), max(ys)
def px(x): return pad + (x - x0) / (x1 - x0) * (W - 2 * pad)
def py(y): return H - pad - (y - y0) / (y1 - y0) * (H - 2 * pad)
dots = "".join(f'<circle cx="{px(x):.1f}" cy="{py(y):.1f}" r="2" fill="#2a6f97"/>'
               for x, y in zip(xs, ys))
ex = []
for k in range(201):
    t = 10 ** (x0 + (x1 - x0) * k / 200)
    ex.append(f"{px(math.log10(t)):.1f},{py(math.log10(exact(h0, C, t))):.1f}")
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">'
       f'<rect width="100%" height="100%" fill="white"/>'
       f'<line x1="{pad}" y1="{H-pad}" x2="{W-pad}" y2="{H-pad}" stroke="black"/>'
       f'<line x1="{pad}" y1="{pad}" x2="{pad}" y2="{H-pad}" stroke="black"/>'
       f'<polyline points="{" ".join(ex)}" fill="none" stroke="#c0392b"/>'
       f'{dots}'
       f'<text x="{W//2-60}" y="{H-12}" font-size="12">log10 t</text>'
       f'<text x="8" y="{pad-10}" font-size="12">log10 h</text>'
       f'<text x="{W-190}" y="{pad+10}" font-size="12">dots: Euler, red: exact</text>'
       f'</svg>')
emit("soap_film_drainage.svg", svg)
