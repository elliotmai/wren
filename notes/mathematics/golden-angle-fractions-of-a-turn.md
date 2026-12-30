# Golden angle versus small fractions of a turn

A hand-worked page. Question: the golden angle is 137.5 degrees (more exactly 137.5078 degrees). Which simple fraction of a full turn, p/q with 1/3 < p/q < 1/2, comes closest to it, and how far off is it in degrees?

## Setup

Golden angle = 360 / phi^2, where phi = (1 + sqrt 5)/2 = 1.6180340, so phi^2 = 2.6180340.

360 / 2.6180340 = 137.507764 degrees.

Fraction of a turn: f = p/q. Angle = 360 p / q. Gap = |360 p/q - 137.507764|.

Range check: 1/3 of a turn = 120 degrees, 1/2 = 180 degrees, so the golden angle (137.5) sits between them, at about 0.382 of a turn.

## Candidates, by hand

| p/q | fraction of turn | angle (deg) | gap (deg) |
|-----|------------------|-------------|-----------|
| 2/5 | 0.4000 | 144.0000 | 6.4922 |
| 3/8 | 0.3750 | 135.0000 | 2.5078 |
| 5/13 | 0.38462 | 138.4615 | 0.9538 |
| 8/21 | 0.38095 | 137.1429 | 0.3649 |
| 13/34 | 0.38235 | 137.6471 | 0.1393 |
| 21/55 | 0.38182 | 137.4545 | 0.0532 |
| 34/89 | 0.38202 | 137.5281 | 0.0203 |
| 55/144 | 0.38194 | 137.5000 | 0.0078 |

Each row is 360 times p/q, then subtract 137.5078 (or the other way round for the sign). For example, 8/21: 360 x 8 = 2880, and 2880 / 21 = 137.1429 (21 x 137 = 2877, remainder 3, 3/21 = 0.1429).

## Observations

- The best fraction with denominator under 10 is 3/8, at 2.5 degrees off. 5/13 brings it to 0.95 degrees.
- The numerators and denominators are Fibonacci numbers (8/21, 13/34, 21/55, 34/89, 55/144). These are the convergents of 1/phi^2 = 0.381966..., whose continued fraction is [0; 2, 1, 1, 1, ...]. Each new convergent is closer, and the error shrinks roughly by a factor of phi^2 (about 2.6) per step: 0.365, 0.139, 0.053, 0.020, 0.008 degrees.
- 55/144 gives exactly 137.5 degrees, which is only 0.0078 degrees short of the golden angle.

## Why it matters

Plants that place leaves or florets at successive golden-angle turns avoid lining up, because no small fraction of a turn is close to the golden angle. A divergence of 1/3 or 2/5 of a turn would stack the new leaf directly over an older one every few steps. The convergent ladder above is the reason the spacing looks so even.

Status: done by hand, checked against the closed form 360 / phi^2. Not yet checked by a script.
