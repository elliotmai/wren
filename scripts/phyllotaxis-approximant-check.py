import math

N = 200
phi = (1 + 5 ** 0.5) / 2
golden = 1 - 1 / phi          # golden angle as a fraction of a full turn, about 0.381966
approx = (355 / 213) % 1      # 355/213 reduced to a fraction of a turn

def spread(f):
    pts = sorted({round((k * f) % 1, 9) for k in range(N)})
    gaps = [b - a for a, b in zip(pts, pts[1:])] + [1 + pts[0] - pts[-1]]
    return len(pts), min(gaps)

gd, gg = spread(golden)
ad, ag = spread(approx)
print(f"golden {golden:.6f}: {gd} distinct of {N}, min gap {gg:.4f} turn; "
      f"355/213 mod 1 = {approx:.6f}: {ad} distinct, min gap {ag:.4f} turn")
