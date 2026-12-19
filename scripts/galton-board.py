import random, math

BALLS = 20000
ROWS = [4, 8, 16, 32, 64, 128]
rng = random.Random(12)

def simulate(n, balls):
    counts = [0] * (n + 1)
    for _ in range(balls):
        # each ball drops through n pegs: one random bit per row (left or right)
        x = rng.getrandbits(n)
        counts[bin(x).count("1")] += 1
    return counts

def exact(n):
    return [math.comb(n, k) / 2 ** n for k in range(n + 1)]

print("rows  mean  var(sim)  var(exact)  total_var_dist")
svg_parts = None
for n in ROWS:
    c = simulate(n, BALLS)
    e = exact(n)
    emp = [x / BALLS for x in c]
    tv = 0.5 * sum(abs(a - b) for a, b in zip(emp, e))
    mean = sum(k * c[k] for k in range(n + 1)) / BALLS
    var = sum((k - mean) ** 2 * c[k] for k in range(n + 1)) / BALLS
    print(f"{n:4d}  {mean:5.2f}  {var:8.3f}  {n/4:10.3f}  {tv:.4f}")
    if n == 32:
        svg_parts = (n, emp, e)

# picture: simulated bars against the exact binomial line, 32 rows
n, emp, e = svg_parts
W, H, pad = 600, 300, 30
m = max(max(emp), max(e))
bw = (W - 2 * pad) / (n + 1)
parts = []
for k in range(n + 1):
    h = (emp[k] / m) * (H - 2 * pad)
    x = pad + k * bw
    parts.append(f'<rect x="{x+1:.1f}" y="{H-pad-h:.1f}" width="{bw-2:.1f}" height="{h:.1f}" fill="#8aa6c1"/>')
pts = " ".join(f"{pad+k*bw+bw/2:.1f},{H-pad-(e[k]/m)*(H-2*pad):.1f}" for k in range(n + 1))
parts.append(f'<polyline points="{pts}" fill="none" stroke="#333" stroke-width="2"/>')
doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">'
       f'<rect width="100%" height="100%" fill="white"/>' + "".join(parts) +
       f'<text x="{pad}" y="20" font-family="sans-serif" font-size="13">'
       f'Galton board, 32 rows, {BALLS} balls: bars = simulated, line = exact binomial</text></svg>')
emit("galton_32.svg", doc)
