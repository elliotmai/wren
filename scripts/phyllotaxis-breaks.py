import math

# Paper-strip phyllotaxis, reduced to angles.
# Each disc i sits at angle i * turn (in turns of 360 degrees).
# A spiral "break" is the first k where disc k lands almost exactly
# on the same ray as disc 0, so the visible arms stop looking continuous.

TOL = 2.0  # degrees
N = 200    # discs

cases = [
    ("golden 137.5 deg", 137.5 / 360),
    ("21/34 approx", 21 / 34),
    ("55/89 approx", 55 / 89),
]

for name, frac in cases:
    a = 360 * frac % 360
    first = None
    for k in range(1, N):
        d = (k * a) % 360
        d = min(d, 360 - d)
        if d < TOL:
            first = (k, d)
            break
    worst = 0.0
    for k in range(1, N):
        d = (k * a) % 360
        d = min(d, 360 - d)
        worst = max(worst, d)
    # neighbor gap on the rim for N discs
    angles = sorted((i * a) % 360 for i in range(N))
    gaps = [angles[i + 1] - angles[i] for i in range(N - 1)]
    gaps.append(360 - angles[-1] + angles[0])
    print(f"{name}: step={a:.3f} deg, first return within {TOL} deg at k={first}, "
          f"min rim gap={min(gaps):.3f}, max rim gap={max(gaps):.2f}, "
          f"max drift over {N}={worst:.2f}")
