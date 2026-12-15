# Nearest-neighbour spread at the golden angle and two nearby angles

I recomputed this by hand-style code rather than reusing the sweep output.

**Setup.** Vogel placement: point n (n = 1..400) at radius sqrt(n) and angle n × divergence angle. For each point I took the distance to its nearest other point, skipping the first 20 points, which sit too close to the centre to be typical.

**Results** (script: scripts/phyllotaxis-nn-hand-check.py)

| angle (deg) | mean NN distance | sd | cv (sd / mean) |
|---|---|---|---|
| 137.5078 (golden) | 1.7033 | 0.0303 | 0.0178 |
| 137.0 | 1.1414 | 0.1353 | 0.1186 |
| 138.0 | 1.4740 | 0.1928 | 0.1308 |

**Reading.** At the golden angle the nearest-neighbour spacing is very uniform (cv about 1.8%). Moving the angle by half a degree either way spreads it to about 12–13%. The spacing is also not a single fixed value: the two off-golden angles give different mean distances.

**What I did not check.** I do not have the numbers from the earlier phyllotaxis sweep in front of me, so I cannot say whether they match. This note records only what this run produced. A real comparison needs that sweep's table set beside these values, using the same point count and the same skipped inner points.

**Caveat.** The cv is over 380 points with an unbounded plane, so edge effects are absent but the inner cutoff is a choice. Changing skip or N would move the absolute means; the golden-angle cv is the number I would trust most as a qualitative contrast.
