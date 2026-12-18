import math

# Sketch of step spacing around a screw dislocation (Burton-Cabrera-Frank style).
# Each turn of the spiral is one monolayer step. The spacing grows slightly with
# radius here (parameter a), so the sketch is a qualitative picture, not a fit.

turns = 6
per_turn = 120
s = 1.0      # base spacing between successive turns (arbitrary units)
a = 0.04     # small growth of spacing with radius (illustrative only)

def r_at(t):
    # radius after t turns
    return s * (t + a * t * t)

pts = []
for i in range(turns * per_turn + 1):
    t = i / per_turn
    r = r_at(t)
    th = 2 * math.pi * t
    pts.append((r * math.cos(th), r * math.sin(th)))

maxr = r_at(turns)
scale = 260.0 / maxr
coords = []
for x, y in pts:
    coords.append("%.2f,%.2f" % (300 + x * scale, 300 - y * scale))

svg = []
svg.append('<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 600 600">')
svg.append('<rect width="600" height="600" fill="#fbfbf7"/>')
svg.append('<polyline fill="none" stroke="#1d3b5a" stroke-width="2" points="%s"/>' % " ".join(coords))
svg.append('<circle cx="300" cy="300" r="4" fill="#b03a2e"/>')
svg.append('<text x="10" y="590" font-size="13" font-family="sans-serif">screw dislocation at center; each turn = one step (sketch)</text>')
svg.append('</svg>')
emit("spiral.svg", "\n".join(svg))

print("turns:", turns, "base spacing:", s, "growth a:", a)
for k in range(turns):
    r0 = r_at(k)
    r1 = r_at(k + 1)
    print("turn %d->%d: radius %.3f -> %.3f, spacing %.3f" % (k, k + 1, r0, r1, r1 - r0))
