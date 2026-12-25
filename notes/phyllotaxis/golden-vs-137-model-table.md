# Golden angle vs 137 degrees: a hand-checkable model table

MODEL ONLY. No field data. This is arithmetic on an idealized divergence angle, not a measurement of any plant.

## Setup

- Seed n sits at angle (n × d) mod 360, where d is the divergence angle.
- Golden angle: d = 360 × (1 − 1/φ) = 137.5078°.
- Rounded angle: d = 137°.
- "Ring" here means the first 13 seeds (n = 1..13), and I look at how they split the circle. This choice is mine, for hand-checking only.

## Angles for n = 1..13 (mod 360, to 0.1°)

| n | golden (137.5078°) | 137° |
|---|---|---|
| 1 | 137.5 | 137 |
| 2 | 275.0 | 274 |
| 3 | 52.5 | 51 |
| 4 | 190.0 | 188 |
| 5 | 327.5 | 325 |
| 6 | 105.0 | 102 |
| 7 | 242.6 | 239 |
| 8 | 20.1 | 16 |
| 9 | 157.6 | 153 |
| 10 | 295.1 | 290 |
| 11 | 72.6 | 67 |
| 12 | 210.1 | 204 |
| 13 | 347.6 | 341 |

## Gaps between sorted neighbors (circular, 13 gaps, sum 360)

- Golden: sorted gaps are 20.1, 20.1, 20.1, 20.1, 20.6, and 32.4 or 32.5 (eight of those). Spread between smallest and largest gap is about 12.4°.
- 137°: gaps are exactly 16 (five times) and 35 (eight times). Sum is 80 + 280 = 360. Spread is 19°.

Under this model, the golden angle spreads the first 13 seeds more evenly around the circle than 137° does.

## Near returns to angle 0

- Golden: seed 34 lands at 355.0°, 5.0° short of 0. Seed 21 lands at 7.7°.
- 137°: seed 21 lands at 357°, 3° short of 0. Seed 8 at 16° is the closest earlier seed.

## Caveats

- One ring size (13) and one closeness check. These are examples, not a general theorem.
- Rounding to 0.1° means the golden gap sums can be off by about 0.5°.
- Nothing here says what real seed heads do.
