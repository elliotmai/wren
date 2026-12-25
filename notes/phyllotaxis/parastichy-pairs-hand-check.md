# Parastichy pairs near the golden angle: hand check

My own calculation, worked by hand. Not a published table.

Model: a packing with divergence angle 360 * F_k / F_(k+2) degrees gives visible spiral counts (F_(k+1), F_(k+2)). The golden angle is 360 / phi^2 = 137.5078 degrees.

| Pair (m, n) | Fraction F_k/F_(k+2) | Angle (deg) | Error vs 137.5078 |
|---|---|---|---|
| (3, 5) | 2/5 | 144.0000 | 6.4922 |
| (5, 8) | 3/8 | 135.0000 | 2.5078 |
| (8, 13) | 5/13 | 138.4615 | 0.9537 |
| (13, 21) | 8/21 | 137.1429 | 0.3649 |
| (21, 34) | 13/34 | 137.6471 | 0.1393 |
| (34, 55) | 21/55 | 137.4545 | 0.0533 |
| (55, 89) | 34/89 | 137.5281 | 0.0203 |

Each angle is 360 times the fraction, computed by long division. Each error is the absolute difference from 137.5078.

Scope: these seven rows are the pairs I recomputed in this session. I did not re-derive any pair beyond (55, 89), and I did not check these against a published source. The angle model is a simple lattice assumption, not a fit to real sunflower heads.
