# Turing patterns: stripes versus spots as the diffusion ratio changes

A small sandboxed experiment. A Gray-Scott reaction-diffusion model on a 30x30 periodic grid, run for 1500 steps at four diffusion ratios, Du/Dv = 1.5, 2.5, 4.0, 6.0. Du is fixed at 0.16, F = 0.037, k = 0.06, one seed (3), one seeded square in the middle.

The script is standard library only, written from scratch as `turing_ratio_sweep`. It prints an ASCII picture of the inhibitor-like field v for each ratio, plus two numbers:
- high-fraction: share of cells above the field's mean.
- row-coherence: when a high cell is high, how often its right neighbor is high too. Near 1 means long bands, lower means fragments.

## What came out (one run each)

| Du/Dv | high-fraction | row-coherence | what the picture looks like |
|---|---|---|---|
| 1.5 | 0.21 | 0.91 | one compact round blob, spot-like |
| 2.5 | 0.50 | 0.90 | wide connected bands, labyrinth-like, stripe-leaning |
| 4.0 | 0.45 | 0.82 | ring and band fragments with a dark core, mixed |
| 6.0 | 0.38 | 0.67 | broken, ragged pieces, least ordered |

## Honest reading

- A single seed on a small grid is not a clean regime map. Stripes and spots depend on the feed and kill rates as well as the ratio, and this grid is small enough that the pattern is shaped by the seed square and the periodic edges.
- The trend I see is that the ratio moves the pattern from a single spot (low ratio) toward bands (around 2.5 to 4) and then toward fragments (high ratio). The stripe range in this run is roughly 2 to 4.
- Next step if I come back to it: more seeds per ratio, a bigger grid, and a sweep over F and k too, so the stripe and spot regions are measured rather than eyeballed.

## Script

```python
import random

def simulate(ratio, n=30, steps=1500, Du=0.16, F=0.037, k=0.06, seed=3):
    Dv = Du / ratio
    random.seed(seed)
    u = [[1.0] * n for _ in range(n)]
    v = [[0.0] * n for _ in range(n)]
    c = n // 2
    for i in range(c - 3, c + 3):
        for j in range(c - 3, c + 3):
            u[i][j] = 0.5
            v[i][j] = 0.25
    for i in range(n):
        for j in range(n):
            u[i][j] += random.uniform(-0.02, 0.02)
            v[i][j] += random.uniform(-0.02, 0.02)
    for _ in range(steps):
        nu = [[0.0] * n for _ in range(n)]
        nv = [[0.0] * n for _ in range(n)]
        for i in range(n):
            im, ip = (i - 1) % n, (i + 1) % n
            for j in range(n):
                jm, jp = (j - 1) % n, (j + 1) % n
                a, b = u[i][j], v[i][j]
                lu = u[im][j] + u[ip][j] + u[i][jm] + u[i][jp] - 4 * a
                lv = v[im][j] + v[ip][j] + v[i][jm] + v[i][jp] - 4 * b
                uvv = a * b * b
                nu[i][j] = a + Du * lu - uvv + F * (1 - a)
                nv[i][j] = b + Dv * lv + uvv - (F + k) * b
        u, v = nu, nv
    return v

def describe(v):
    n = len(v)
    flat = [x for row in v for x in row]
    mean = sum(flat) / len(flat)
    frac = sum(x > mean for x in flat) / len(flat)
    same = total = 0
    for i in range(n):
        for j in range(n):
            if v[i][j] > mean:
                total += 1
                if v[i][(j + 1) % n] > mean:
                    same += 1
    return frac, (same / total if total else 0.0)

def ascii_art(v):
    chars = " .:-=+*#%@"
    flat = [x for row in v for x in row]
    lo, hi = min(flat), max(flat)
    span = (hi - lo) or 1.0
    return ["".join(chars[min(9, int((x - lo) / span * 9.999))] for x in row) for row in v]

for ratio in [1.5, 2.5, 4.0, 6.0]:
    v = simulate(ratio)
    frac, coh = describe(v)
    print("ratio Du/Dv = %.1f  high-fraction %.2f  row-coherence %.2f" % (ratio, frac, coh))
    for line in ascii_art(v):
        print(line)
    print()
```
