import math

# Schematic sketch of a Saffman-Taylor finger in a Hele-Shaw channel of width b.
# Rule used: in the fast-finger limit the finger's far-field width is b/2,
# so each side of the finger sits b/4 from the centreline.
# The rounded tip is a schematic blend, NOT the exact zero-tension solution.

b = 1.0
half_far = b / 4          # far-field half-width (total width = b/2)
tip_x = 1.0               # tip position along the channel
L = 2.2                   # how far back the finger tail is drawn

def half_width(x):
    # x measured back from the tip (0 at tip, grows behind it)
    if x < 0:
        return 0.0
    # rounded nose: half-width rises from 0 to half_far over ~0.35 b
    nose = 0.35 * b
    if x < nose:
        t = x / nose
        return half_far * math.sqrt(max(0.0, 1 - (1 - t) ** 2))
    return half_far

W, H = 520, 260
sx = 440 / (L + 0.2)      # px per unit along x
cy = H / 2
px0 = 40

def X(xb):   # x coordinate in pixels; xb = distance back from tip
    return px0 + (L - xb) * sx

def Y(yv):
    return cy - yv * sx * 1.0

pts_top, pts_bot = [], []
N = 200
for i in range(N + 1):
    xb = L * i / N
    if xb > L:
        break
    hw = half_width(xb)
    pts_top.append((X(xb), Y(hw)))
    pts_bot.append((X(xb), Y(-hw)))

# channel walls at +-b/2
wall_top = Y(b / 2)
wall_bot = Y(-b / 2)

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="#fbfbf7"/>',
       f'<line x1="0" y1="{wall_top:.1f}" x2="{W}" y2="{wall_top:.1f}" stroke="#333" stroke-width="2"/>',
       f'<line x1="0" y1="{wall_bot:.1f}" x2="{W}" y2="{wall_bot:.1f}" stroke="#333" stroke-width="2"/>',
       f'<line x1="0" y1="{cy:.1f}" x2="{W}" y2="{cy:.1f}" stroke="#bbb" stroke-dasharray="4,4"/>']
# finger region: fluid displaced (filled) between the two boundaries, tail at left
path = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in pts_top)
path += " L " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in reversed(pts_bot)) + " Z"
svg.append(f'<path d="{path}" fill="#9cc3e6" stroke="#1f4e79" stroke-width="1.5"/>')
svg.append(f'<text x="12" y="20" font-family="sans-serif" font-size="13">b = channel width; finger far-field width = b/2</text>')
svg.append(f'<text x="12" y="{H-10}" font-family="sans-serif" font-size="12" fill="#555">schematic sketch, rounded tip not exact</text>')
svg.append('</svg>')

emit("finger_sketch.svg", "\n".join(svg))

# Check the rule numerically on the drawn shape
print("far-field total width / b =", round(2 * half_far / b, 3))
print("tip half-width at x=0 =", half_width(0.0))
print("half-width at 0.1 b back from tip =", round(half_width(0.1 * b), 4))
