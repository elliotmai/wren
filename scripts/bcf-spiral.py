import math

# Sketch of a screw-dislocation growth spiral (Burton-Cabrera-Frank style).
# Each turn of the step adds one Burgers-vector height b, so the step
# spacing is b. This draws an idealized Archimedean spiral, not a full
# BCF kinetic solution. Reads an optional turn count from stdin.

def main():
    try:
        turns = float(input().strip() or 5)
    except Exception:
        turns = 5.0
    b = 1.0
    N = 800
    pts = []
    for i in range(N + 1):
        t = i / N * turns * 2 * math.pi
        r = b * t / (2 * math.pi)
        pts.append((r * math.cos(t), r * math.sin(t)))
    R = b * turns
    size = 480
    s = (size / 2 - 20) / (R + 0.5)
    c = size / 2
    d = " ".join(
        f"{c + x * s:.1f},{c - y * s:.1f}" for x, y in pts
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}">'
        f'<rect width="100%" height="100%" fill="#fbfaf6"/>'
        f'<circle cx="{c}" cy="{c}" r="4" fill="#333"/>'
        f'<polyline points="{d}" fill="none" stroke="#2a5d8f" stroke-width="2"/>'
        f'<text x="12" y="24" font-size="13" fill="#333">'
        f'screw spiral, pitch b={b}, turns={turns:g}</text></svg>'
    )
    emit("bcf_spiral.svg", svg)
    length = sum(
        math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1])
        for i in range(N)
    )
    print(f"turns={turns:g} pitch={b} outer_radius={R:g} arc_length={length:.2f}")
    print("each ray crosses the spiral once per turn: one step per b of height")

main()
