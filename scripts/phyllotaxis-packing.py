import math

# Vogel model: point i sits at radius c*sqrt(i), angle i*golden angle.
GA = math.pi * (3 - math.sqrt(5))
FIB = {1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233}

def points(n):
    return [(math.sqrt(i) * math.cos(i * GA), math.sqrt(i) * math.sin(i * GA)) for i in range(n)]

def nearest_offsets(n):
    p = points(n)
    offs = {}
    for i in range(n):
        best, bj = None, None
        xi, yi = p[i]
        for j in range(n):
            if j == i:
                continue
            d = (p[j][0] - xi) ** 2 + (p[j][1] - yi) ** 2
            if best is None or d < best:
                best, bj = d, j
        off = abs(i - bj)
        offs[off] = offs.get(off, 0) + 1
    return offs

for n in (100, 300, 800):
    offs = nearest_offsets(n)
    total = sum(offs.values())
    fib = sum(v for k, v in offs.items() if k in FIB)
    top = sorted(offs.items(), key=lambda kv: -kv[1])[:6]
    print(f"n={n}: nearest-neighbor index offsets that are Fibonacci: {fib}/{total} ({100*fib/total:.1f}%)")
    print("  most common offsets:", top)

n = 500
pts = points(n)
s = 9.0
out = ['<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="-300 -300 600 600">',
       '<rect x="-300" y="-300" width="600" height="600" fill="white"/>']
for i, (x, y) in enumerate(pts):
    hue = int(360 * i / n)
    out.append(f'<circle cx="{x*s:.2f}" cy="{y*s:.2f}" r="3" fill="hsl({hue},60%,45%)"/>')
out.append('</svg>')
emit("phyllotaxis_500.svg", "\n".join(out))
