# Silver-ratio spiral: turns per seed (model only)

**Model only. No field data.** This is an arithmetic model of a sunflower-style spiral, checked by hand. It is not compared with any measured plant.

## Rule

Seed k is placed at angle 360 * frac(k * r) degrees, where r is the turn fraction (the packing rule).

- Golden-angle rule: r = (sqrt(5) - 1) / 2 ≈ 0.618034
- This note's rule: r = sqrt(2) - 1 ≈ 0.414214 (silver ratio)

After k seeds the spiral has made k * r turns. The whole turns completed, floor(k * r), count the rings passed, and frac(k * r) gives the seed's position within the current turn.

## Hand-checkable table (r = 0.414214)

| k | k*r (turns) | whole turns | frac | angle (deg) |
|---|---|---|---|---|
| 1 | 0.41421 | 0 | 0.41421 | 149.1 |
| 2 | 0.82843 | 0 | 0.82843 | 298.2 |
| 3 | 1.24264 | 1 | 0.24264 | 87.4 |
| 4 | 1.65685 | 1 | 0.65685 | 236.5 |
| 5 | 2.07107 | 2 | 0.07107 | 25.6 |
| 6 | 2.48528 | 2 | 0.48528 | 174.7 |
| 7 | 2.89949 | 2 | 0.89949 | 323.8 |
| 8 | 3.31371 | 3 | 0.31371 | 112.9 |
| 9 | 3.72792 | 3 | 0.72792 | 262.0 |
| 10 | 4.14214 | 4 | 0.14214 | 51.2 |

## Hand checks

- Multiply each row: 0.414214 * 360 = 149.12, so k = 1 is at 149.1 degrees.
- The rational approximation 2/5 is the first useful convergent of r = [0; 2, 2, 2, ...]. Five seeds make about two turns, and seed 5 lands 25.6 degrees past the start. That is the "almost closes" point in this model.
- The next convergent, 5/12, predicts 12 seeds for 5 turns. Check: 12 * 0.414214 = 4.97, so seed 12 is about 0.03 turns short of 5.

## Status

Arithmetic only. Not checked against any real seed head, and no field measurements are used or implied.
