import math, collections

def main():
    try:
        N = int(input().strip())
    except Exception:
        N = 300
    GA = math.radians(137.50776405)
    pts = []
    for i in range(1, N + 1):
        r = math.sqrt(i)
        t = i * GA
        pts.append((r * math.cos(t), r * math.sin(t)))
    # nearest neighbours by distance; record index offsets |i-j|
    offs = collections.Counter()
    for i, (x, y) in enumerate(pts):
        d = []
        for j, (u, v) in enumerate(pts):
            if j != i:
                d.append(((x - u) ** 2 + (y - v) ** 2, j))
        d.sort()
        for _, j in d[:6]:
            offs[abs(i - j)] += 1
    top = offs.most_common(14)
    fib = {1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233}
    print("N =", N)
    print("most common index offsets among 6 nearest neighbours:")
    for k, c in top:
        tag = " (Fibonacci)" if k in fib else ""
        print(f"  offset {k:4d}: {c:5d}{tag}")
    # small svg sketch
    s = 260.0 / math.sqrt(N)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="-300 -300 600 600" width="600" height="600">',
             '<rect x="-300" y="-300" width="600" height="600" fill="#fbfaf5"/>']
    for i, (x, y) in enumerate(pts):
        hue = int(360 * i / N)
        parts.append(f'<circle cx="{x*s:.2f}" cy="{y*s:.2f}" r="3" fill="hsl({hue},45%,40%)"/>')
    parts.append('</svg>')
    emit("sketch.svg", "\n".join(parts))

main()
