# Fibonacci spiral counts: a hand-checkable model

**This is a model, not a measurement.** The rows are idealized packings built from one rule, so you can check the arithmetic by hand.

## The rule

Place a new element at a fixed turn angle (the divergence angle) after the last one. If that angle is the golden angle, the two sets of spirals (parastichies) that run through the packing have counts that are consecutive Fibonacci numbers.

Golden angle check:

- Full turn = 360°. Golden fraction of a turn = 1 − 1/φ ≈ 0.381966.
- Divergence = 0.381966 × 360° ≈ 137.51°.

## Table

| Model packing | Divergence used | Left spirals | Right spirals | Adjacent Fibonacci? | Ratio (larger/smaller) |
|---|---|---|---|---|---|
| Small cone-like head | 137.5° | 5 | 8 | yes (5, 8) | 1.600 |
| Mid cone-like head | 137.5° | 8 | 13 | yes (8, 13) | 1.625 |
| Large head | 137.5° | 13 | 21 | yes (13, 21) | 1.615 |
| Sunflower-scale head | 137.5° | 34 | 55 | yes (34, 55) | 1.618 |
| Very large head | 137.5° | 55 | 89 | yes (55, 89) | 1.618 |

## Hand checks

1. Adjacent test: each pair is two neighbors in 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89. Pairs are always neighbors.
2. Ratio test: 89/55 = 1.6182, and φ = 1.6180. The ratio settles toward φ as the numbers grow.
3. Divergence test: 360 × 0.381966 = 137.508°, which is the angle used.

## Notes

- Real plants are messier: counts vary within a single head, and many heads show non-Fibonacci pairs.
- The table only shows that the golden angle produces neighboring Fibonacci pairs. It does not claim any particular plant follows the rule.
