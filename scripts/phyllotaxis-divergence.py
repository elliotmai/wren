import math

DEFAULT = [137.5, 137.3, 137.0, 137.8, 138.5, 136.0]
N = 500
PANEL = 300

def parse(line):
    vals = []
    for tok in line.split():
        try:
            vals.append(float(tok))
        except ValueError:
            pass
    return vals or DEFAULT

def returns(angle, kmax=80, tol=0.03):
    # k values where k*angle/360 is close to a whole number:
    # these are the parastichy-like near-returns of the pattern
    t = angle / 360.0
    out = []
    for k in range(1, kmax + 1):
        f = (k * t) % 1.0
        d = min(f, 1.0 - f)
        if d < tol:
            out.append((k, round(d, 4)))
    return out

def panel(angle):
    c = 0.45 * PANEL / math.sqrt(N)
    cx = cy = PANEL / 2
    parts = []
    for n in range(N):
        r = c * math.sqrt(n)
        th = math.radians(n * angle)
        x = cx + r * math.cos(th)
        y = cy + r * math.sin(th)
        hue = int(n * 360 / N) % 360
        parts.append('<circle cx="%.2f" cy="%.2f" r="1.8" fill="hsl(%d,70%%,45%%)"/>' % (x, y, hue))
    label = '<text x="6" y="16" font-size="13" font-family="sans-serif">%.1f deg</text>' % angle
    return '<g>' + ''.join(parts) + label + '</g>'

def main():
    try:
        line = input()
    except EOFError:
        line = ""
    angles = parse(line)
    cols = 3
    rows = (len(angles) + cols - 1) // cols
    W = cols * PANEL
    H = rows * PANEL
    body = []
    for i, a in enumerate(angles):
        ox = (i % cols) * PANEL
        oy = (i // cols) * PANEL
        body.append('<g transform="translate(%d,%d)">' % (ox, oy)
                    + '<rect width="%d" height="%d" fill="none" stroke="#ccc"/>' % (PANEL, PANEL)
                    + panel(a) + '</g>')
        print("angle %.2f  deviation from 137.508 = %+.3f" % (a, a - 137.508))
        print("  near-returns (k, offset):", returns(a)[:5])
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
           % (W, H, W, H) + ''.join(body) + '</svg>')
    emit("phyllotaxis_panels.svg", svg)
    lines = ["Phyllotaxis divergence sweep, N=%d points per panel." % N,
             "Golden angle = 137.508 deg. Each panel: point n at angle n*a, radius ~ sqrt(n).",
             ""]
    for a in angles:
        lines.append("%.2f deg: near-returns %s" % (a, returns(a)[:5]))
    emit("phyllotaxis_notes.txt", "\n".join(lines) + "\n")

main()
