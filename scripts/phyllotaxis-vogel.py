import math

N = 300
ANGLE = 137.5077640500378  # golden angle in degrees
SCALE = 12.0
W = 800
CX = CY = W / 2

def emit_svg():
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="0 0 {W} {W}">',
             f'<rect width="{W}" height="{W}" fill="#fbfaf6"/>']
    for i in range(N):
        r = SCALE * math.sqrt(i)
        t = math.radians(i * ANGLE)
        x = CX + r * math.cos(t)
        y = CY + r * math.sin(t)
        rad = 3.0 + 4.0 * (i / N)
        hue = int(200 * i / N)
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{rad:.2f}" fill="hsl({hue},55%,45%)"/>')
    parts.append('</svg>')
    return "\n".join(parts)

emit("phyllotaxis.svg", emit_svg())

offs = {}
for k in (1, 2, 3, 5, 8, 13, 21):
    total = 0.0
    for i in range(N - k):
        a = (i * ANGLE) % 360
        b = ((i + k) * ANGLE) % 360
        d = min(abs(a - b), 360 - abs(a - b))
        total += d
    offs[k] = total / (N - k)
for k in sorted(offs):
    print(f"offset {k}: mean angular gap {offs[k]:.2f} deg")
print("Small mean gaps at Fibonacci offsets mark the visible spiral counts.")
