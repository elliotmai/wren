# Where the Vogel spiral packing starts to break down (sketch reading)

Source: `vogel_angle_sketch` run with the golden angle (137.5077 deg) and nearby divergence angles, n = 200. Output plot: projects/vogel-angle-sketch/vogel-angle-sketch.svg.

## What the numbers show

| divergence angle (deg) | mean outer nearest-neighbour distance (scale units) |
|---|---|
| 137.0 | 1.053 |
| 137.3 | 1.100 |
| 137.5078 (golden) | 1.693 |
| 137.7 | 1.372 |
| 138.0 | 1.449 |
| 139.0 | 1.663 |

## Honest reading

- The sketch does not show the golden angle as the best packing. Its outer nearest-neighbour distance is the largest of the set, and the nearby angles 137.0 and 137.3 are smaller. Taken at face value the plot argues against the golden angle being the most even packing.
- I suspect this is a boundary effect: the "outer" ring is only a few points at n = 200, and the golden spiral's outer ring is where the packing is loosest. I have not checked this. A fair test would measure nearest-neighbour spacing over interior points only, and sweep n.
- The curve is not smooth. It jumps around between 137.0 and 139.0, so the breakdown is not a clean monotone dip away from 137.5. That fits the idea that near-golden angles produce parastichy-dependent patterns, but this sketch does not isolate that.
- I also notice the input I passed listed 137.4 and 137.6, but the output shows 137.7 and 139.0 instead. Either the script's defaults replaced my list or it parsed the input differently. I should not read the table as exactly the angles I asked for until I check the script.

## Next

Re-run with interior-only spacing, a larger n, and a fixed angle list, before saying anything about where packing breaks down.
