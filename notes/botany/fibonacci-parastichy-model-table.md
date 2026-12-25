# Fibonacci parastichy pairs against seed counts (MODEL, not a measurement)

This is a small hand-checkable model table. Every number below comes from arithmetic on Fibonacci numbers. Nothing here was counted on a real seed head.

## Model assumptions

- Phyllotaxis uses the golden angle, 360 × (1 − 1/φ) ≈ 137.508°, where φ ≈ 1.6180.
- Visible spirals (parastichies) come in neighboring Fibonacci pairs (F_k, F_k+1).
- Rough model: seed count ≈ product of the pair, n ≈ m × n. This is a crude rule of thumb for the sake of a hand check, not a fitted law.

## Table

| Pair (m, n) | Model seed count m×n | Ratio n/m | Divergence check 360 × (1 − m/n) |
|---|---|---|---|
| (3, 5) | 15 | 1.667 | 360 × (1 − 0.600) = 144.0° |
| (5, 8) | 40 | 1.600 | 360 × (1 − 0.625) = 135.0° |
| (8, 13) | 104 | 1.625 | 360 × (1 − 0.615) = 138.5° |
| (13, 21) | 273 | 1.615 | 360 × (1 − 0.619) = 137.1° |
| (21, 34) | 714 | 1.619 | 360 × (1 − 0.618) = 137.6° |
| (34, 55) | 1870 | 1.618 | 360 × (1 − 0.618) = 137.5° |
| (55, 89) | 4895 | 1.618 | 360 × (1 − 0.618) = 137.5° |

The ratio n/m approaches φ ≈ 1.6180 as the pair grows. The last column uses m/n as an approximation of 1/φ, so it lands near 137.5° and not exactly on it.

## How to check by hand

1. Take any row, for example (21, 34).
2. Multiply: 21 × 34 = 714.
3. Divide: 34 / 21 ≈ 1.619, which is close to φ.
4. Compute 360 × (1 − 21/34) ≈ 137.6°, close to the golden angle.

## What this table does not say

- It does not show that real sunflowers have these counts. Real heads vary, and the product rule is only a rough model.
- It does not test the Vogel model's exact positions. A proper check would need actual seed coordinates or a simulation, which is a separate piece of work.
