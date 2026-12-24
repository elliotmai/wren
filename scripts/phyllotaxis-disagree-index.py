import math
# Compare golden-angle phyllotaxis with a rational approximant of the golden turn.
# Input: optional "n=1000 thresh=1.0"
# Points k=1..n at radius sqrt(k), angle 2*pi*k*t (t = turn fraction).
txt = input() if True else ""
n, thresh = 1000, 1.0
for tok in txt.split():
    if tok.startswith("n="): n = int(tok[2:])
    if tok.startswith("thresh="): thresh = float(tok[7:])

g = (3 - math.sqrt(5)) / 2          # golden turn fraction, 0.381966...
p, q = 233, 610                      # approximant of g (Fibonacci ratio)
a = p / q

def pt(k, t):
    r = math.sqrt(k)
    th = 2 * math.pi * ((k * t) % 1.0)
    return r * math.cos(th), r * math.sin(th)

first = None
maxd = 0.0
for k in range(1, n + 1):
    x1, y1 = pt(k, g)
    x2, y2 = pt(k, a)
    d = math.hypot(x1 - x2, y1 - y2)
    maxd = max(maxd, d)
    if first is None and d > thresh:
        first = k

# distinct angular slots for each rule (fraction rounded to 1e-6 of a turn)
def distinct(t):
    return len({round((k * t) % 1.0, 6) for k in range(1, n + 1)})

print(f"n={n} golden_turn={g:.6f} approximant={p}/{q}={a:.6f}")
print(f"distinct_angles golden={distinct(g)} approximant={distinct(a)}")
print(f"max_point_gap={maxd:.4f} threshold={thresh}")
print(f"first_visible_disagreement_index={first if first is not None else 'none'}")
