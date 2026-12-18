import math

GOLDEN = 360 * (3 - math.sqrt(5)) / 2  # golden angle in degrees, about 137.5078

def convergents(x, n=8):
    out, h0, h1, k0, k1 = [], 0, 1, 1, 0
    for _ in range(n):
        a = math.floor(x)
        h0, h1 = h1, a * h1 + h0
        k0, k1 = k1, a * k1 + k0
        out.append((h1, k1))
        if x - a < 1e-12:
            break
        x = 1 / (x - a)
    return out

def seeds(n, div, c=10.0):
    pts = []
    for i in range(n):
        r = c * math.sqrt(i)
        t = math.radians(div * i)
        pts.append((r * math.cos(t), r * math.sin(t), i))
    return pts

N = 300
pts = seeds(N, GOLDEN)
R = 10 * math.sqrt(N) + 15
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-R} {-R} {2*R} {2*R+60}" width="700">',
       '<rect x="%d" y="%d" width="%d" height="%d" fill="white"/>' % (-R, -R, 2*R, 2*R+60)]
for x, y, i in pts:
    hue = (i * 0.618034) % 1.0
    rad = 6 if i < 12 else 4.5
    col = f"hsl({int(hue*360)},60%,45%)"
    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{rad}" fill="{col}"/>')
svg.append(f'<text x="{-R+8}" y="{R+30}" font-size="12" font-family="sans-serif">golden angle {GOLDEN:.4f} deg, N={N}. Big dots (i&lt;12): rule not yet settled.</text>')
svg.append('</svg>')
emit("sunflower_golden.svg", "\n".join(svg))

print(f"golden angle = {GOLDEN:.4f} deg")
print("divergence(deg)  convergent denominators of a/360")
for div in [137.5078, 137.3, 137.0, 138.0, 140.0, 144.0]:
    cv = convergents(div / 360.0, 6)
    print(f"{div:8.4f}        " + " ".join(str(q) for _, q in cv))
print("Rule holds near golden angle and large enough N to show the pair. Off golden, or at small N, the count is not Fibonacci.")
