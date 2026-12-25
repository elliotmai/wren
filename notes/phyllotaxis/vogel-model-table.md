# Vogel phyllotaxis: hand-checkable model table

**Model only. No field data.** This note uses Vogel's idealized model, not measurements of any plant. Seed n sits at radius sqrt(n) (in units of the spacing constant c, set to 1) and at angle n × θ, taken mod 360°.

## Rings: seeds per ring do not depend on θ

Ring k is the set of seeds with k² ≤ n ≤ (k+1)² − 1, so ring k holds 2k + 1 seeds, for any divergence angle θ.

| Ring k | n range | Seeds in ring |
|---|---|---|
| 0 | 0 | 1 |
| 1 | 1–3 | 3 |
| 2 | 4–8 | 5 |
| 3 | 9–15 | 7 |
| 4 | 16–24 | 9 |

Only the angles change with θ. The ring counts come from the sqrt law alone.

## Angular position (degrees, mod 360) for n = 1…12

Check by hand: multiply n × θ, then subtract 360 until the value is below 360.

| n | sqrt(n) | θ = 137.5078° (golden) | θ = 137° | θ = 144° | θ = 120° |
|---|---|---|---|---|---|
| 1 | 1.000 | 137.51 | 137 | 144 | 120 |
| 2 | 1.414 | 275.02 | 274 | 288 | 240 |
| 3 | 1.732 | 52.52 | 51 | 72 | 0 |
| 4 | 2.000 | 190.03 | 188 | 216 | 120 |
| 5 | 2.236 | 327.54 | 325 | 0 | 240 |
| 6 | 2.449 | 105.05 | 102 | 144 | 0 |
| 7 | 2.646 | 242.55 | 239 | 288 | 120 |
| 8 | 2.828 | 20.06 | 16 | 72 | 240 |
| 9 | 3.000 | 157.57 | 153 | 216 | 0 |
| 10 | 3.162 | 295.08 | 290 | 0 | 120 |
| 11 | 3.317 | 72.58 | 67 | 144 | 240 |
| 12 | 3.464 | 210.09 | 204 | 288 | 0 |

## What the table shows

- **Golden angle (137.5078°):** no repeat in the first 12 seeds. Positions spread out, which is why the model gives an even packing.
- **137°:** close to golden, but the points drift relative to the golden case over more seeds. The small difference compounds as n grows.
- **144° (= 2/5 of 360):** the angles repeat every 5 seeds, giving 5 spokes.
- **120° (= 1/3 of 360):** the angles repeat every 3 seeds, giving 3 spokes. Rational angles like this give radial lines instead of a spread-out packing.

## Limits

- This is an idealized model. It is not checked against any real plant, cone, or flower.
- Real phyllotaxis involves growth dynamics that this model leaves out.
