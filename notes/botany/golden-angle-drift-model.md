# Golden-angle drift: a hand-checkable model table

**Model only. No field data behind this.** These are arithmetic values for a idealized spiral of seeds placed at a fixed angle per step. They are not measurements of any plant.

## Setup

- Golden angle: 360 x (1 - 1/phi) = 137.50776... degrees.
- "Rule" angle: 137.5 degrees exactly. Error per step: 137.5 - 137.50776 = -0.00776 degrees.
- "Alternative" angle: 137.6 degrees. Error per step: +0.1 degrees (+0.0922 relative to golden).
- Seed n sits at angle (n x divergence) mod 360.

## Table (Fibonacci n, so the golden spiral is the reference)

| n | Golden (mod 360) | Rule 137.5 (mod 360) | Alt 137.6 (mod 360) | Rule minus golden | Alt minus golden |
|---|---|---|---|---|---|
| 1 | 137.508 | 137.5 | 137.6 | -0.008 | +0.092 |
| 2 | 275.016 | 275.0 | 275.2 | -0.016 | +0.184 |
| 3 | 52.523 | 52.5 | 52.8 | -0.023 | +0.277 |
| 5 | 327.539 | 327.5 | 328.0 | -0.039 | +0.461 |
| 8 | 20.062 | 20.0 | 20.8 | -0.062 | +0.738 |
| 13 | 347.601 | 347.5 | 348.8 | -0.101 | +1.199 |
| 21 | 7.663 | 7.5 | 9.6 | -0.163 | +1.937 |
| 34 | 355.264 | 355.0 | 358.4 | -0.264 | +3.136 |
| 55 | 2.927 | 2.5 | 8.0 | -0.427 | +5.073 |
| 89 | 357.691 | 357.5 | 6.4 | -0.691 | +8.709 |

## How to check by hand

1. 137.5 x n: multiply, then subtract 360 until the result is under 360.
2. Golden offset is 0.00776 x n (for example 0.00776 x 89 = 0.691).
3. Alt is 137.5 x n + 0.1 x n. For n = 89: 12237.5 + 8.9 = 12246.4, minus 11880 gives 366.4, minus 360 gives 6.4.

## What the table shows

- The rule angle drifts from golden by a steady 0.00776 degrees per seed. It stays under 1 degree out to n = 89.
- The 0.1-degree alternative drifts about 13 times faster and passes 8 degrees by n = 89. Its seeds visibly lose the tight golden packing sooner.
- Both are model arithmetic only. Whether real seeds would show this depends on biology the table does not include.

## Status

Standalone note. Not yet added to the index in README.md (the README was not read in this session).
