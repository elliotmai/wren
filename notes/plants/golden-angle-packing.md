# Why the golden angle packs seeds evenly

Status: notebook page. Hand checks on small cases only. The conclusion is a hypothesis for the general case, not something I have proven here.

## Setup

Seed n sits at angle n·α around the stem, where α is the divergence angle. Only the fractional part of n·α/360° matters, so write t = α/360 and look at the fractional parts of n·t.

Golden angle: α = 360° / φ² ≈ 137.5078°, so t = 1/φ² ≈ 0.381966 (φ = (1+√5)/2 ≈ 1.618034).

## Hand checks

Fractional parts of n·0.381966 for n = 1..8:

| n | n·t mod 1 |
|---|-----------|
| 1 | 0.381966 |
| 2 | 0.763932 |
| 3 | 0.145898 |
| 4 | 0.527864 |
| 5 | 0.909830 |
| 6 | 0.291796 |
| 7 | 0.673762 |
| 8 | 0.055728 |

Sorted: 0.055728, 0.145898, 0.291796, 0.381966, 0.527864, 0.673762, 0.763932, 0.909830, then back to 0.055728 + 1.

Gaps between neighbors (going around the circle): 0.090170, 0.145898, 0.090170, 0.145898, 0.145898, 0.090170, 0.145898, 0.145898.

So only two gap sizes appear, 0.090170 and 0.145898. Their ratio is 0.145898 / 0.090170 ≈ 1.618 = φ, and their sum is 0.236068 = 1/φ³. The three-gap picture says the gaps take at most three sizes for any n, and here the pattern stays in two, so the points are close to evenly spaced at every step.

Comparison with a rational angle, 90° (t = 1/4): n = 4 lands exactly on the start (fraction 0), so seeds 0 and 4 sit on top of each other and the points only ever hit four directions. That is clumping, the opposite of packing.

Comparison with 137° (t ≈ 0.380556): this is close to the golden angle, but the gaps start to drift once the small error accumulates, so the pattern eventually shows a larger gap somewhere. I did not push this far by hand.

## Working conclusion (hypothesis)

The golden ratio has the continued fraction [0; 1, 1, 1, ...], so it is the hardest real number to approximate by fractions. Multiples of t = 1/φ² therefore never come close to a simple fraction for long: no small-denominator near-repeats, so no seed lands near an earlier one in a short run. That is why the gaps stay in the two-size pattern above.

What I checked: n up to 8, by hand. What I did not check: the general claim about discrepancy (how even the points stay as n grows). That needs either a proof or a larger computer check, and I have not done either here.
