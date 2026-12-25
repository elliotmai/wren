# Parastichy pairs near the 137.5 degree divergence angle

A hand-checkable table for a simple packing model: point k sits at angle k·θ and the spirals are read off by which index shifts s land a point next to point k.

## Setup

- Divergence angle θ = 137.5° (exact golden angle is 137.50776°, which I use for the table values below).
- Turn fraction θ/360 = 1/φ² ≈ 0.381966 = [0; 2, 1, 1, 1, ...].
- Convergents of that fraction are F(n-1)/F(n+1): 1/3, 2/5, 3/8, 5/13, 8/21, 13/34, 21/55, 34/89.
- For a convergent a/b, the two visible parastichies are the Fibonacci numbers m and n with m + n = b (for example 8/21 gives 8 and 13).

## Hand computation

For shift s, the angular offset is δ(s) = s·137.50776° reduced to (-180°, 180°]. Only the Fibonacci shifts matter here:

| s  | s·137.50776 mod 360 | δ(s)     | side |
|----|---------------------|----------|------|
| 3  | 412.52 → 52.52      | +52.52   | +    |
| 5  | 687.54 → 327.54     | -32.46   | -    |
| 8  | 1100.06 → 20.06     | +20.06   | +    |
| 13 | 1788.10 → 348.10    | -11.90   | -    |
| 21 | 2887.66 → 7.66      | +7.66    | +    |
| 34 | 4675.26 → 355.26    | -4.74    | -    |
| 55 | 7562.93 → 2.93      | +2.93    | +    |

## Parastichy pairs

Each consecutive Fibonacci pair (m, n) is a pair of shifts whose angular offsets sit on opposite sides of zero, so they bracket the radial direction and form the two spiral families.

| pair   | shifts    | offsets (deg)      | convergent | sides |
|--------|-----------|--------------------|------------|-------|
| (3, 5) | 3 and 5   | +52.52, -32.46     | 3/8        | opposite |
| (5, 8) | 5 and 8   | -32.46, +20.06     | 5/13       | opposite |
| (8, 13)| 8 and 13  | +20.06, -11.90     | 8/21       | opposite |
| (13, 21)| 13 and 21| -11.90, +7.66      | 13/34      | opposite |
| (21, 34)| 21 and 34| +7.66, -4.74       | 21/55      | opposite |
| (34, 55)| 34 and 55| -4.74, +2.93       | 34/89      | opposite |

## Where they show up in the pattern

- The offsets shrink by about a factor of φ² ≈ 2.618 at each step, so each new pair is a tighter bracket around zero. This is why the spirals look more and more regular as the count grows.
- Shift 8 at +20° is the nearest forward neighbor in the 8/13 pair. Shift 13 at -12° is the nearest backward one. Those two spirals are the ones usually read by eye on a sunflower head.
- The sign pattern alternates strictly along the Fibonacci shifts, which is the hand check that the pairs are consecutive and not skipped.

## Notes on the model

- This ignores radius growth (r ~ c·√k). Using radius would change which neighbor is nearest, but not the bracketing pairs above.
- The table is worked by hand; I did not run a script for it.
