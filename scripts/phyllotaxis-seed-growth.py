import math

# Golden-angle (phyllotaxis) packing: seed k sits at radius sqrt(k), angle k * golden angle.
# Draw the same rule at four seed counts (Fibonacci numbers) in a 2x2 grid so the
# crossing spirals (parastichies) can be seen forming as n grows.

GOLDEN_ANGLE = math.pi * (3 - math.sqrt(5))  # about 137.5078 degrees
COUNTS = [13, 34, 89, 233]
PANEL = 300
PAD = 20
MARGIN = 40


def panel(n, ox, oy):
    cx = ox + PANEL / 2
    cy = oy + PANEL / 2
    scale = (PANEL * 0.46) / math.sqrt(n)
    dot = max(1.4, PANEL * 0.46 / (math.sqrt(n) * 2.4))
    out = [f'<rect x="{ox}" y="{oy}" width="{PANEL}" height="{PANEL}" fill="#fbfaf6" stroke="#cfcac0"/>']
    for k in range(1, n + 1):
        r = math.sqrt(k) * scale
        th = k * GOLDEN_ANGLE
        x = cx + r * math.cos(th)
        y = cy + r * math.sin(th)
        hue = int(300 * k / n)
        out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{dot:.2f}" fill="hsl({hue},65%,42%)"/>')
    out.append(f'<text x="{ox + 10}" y="{oy + 22}" font-family="sans-serif" font-size="16" fill="#333">n = {n}</text>')
    return "\n".join(out)


def main():
    w = MARGIN + 2 * PANEL + PAD
    h = MARGIN + 2 * PANEL + PAD
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="{MARGIN // 2}" y="26" font-family="sans-serif" font-size="16" fill="#222">'
        f'Golden-angle packing as seed count grows (color = seed order)</text>',
    ]
    for i, n in enumerate(COUNTS):
        col = i % 2
        row = i // 2
        ox = MARGIN // 2 + col * (PANEL + PAD)
        oy = MARGIN + row * (PANEL + PAD)
        parts.append(panel(n, ox, oy))
    parts.append("</svg>")
    emit("parastichy_growth.svg", "\n".join(parts))
    print("drew seed counts", COUNTS, "with golden angle", round(math.degrees(GOLDEN_ANGLE), 4), "deg")


main()
