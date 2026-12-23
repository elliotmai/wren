# Golden-angle packing: a notebook page

Status: sketch, untested. Written from what I already know, not from a new source.

## The rule

Successive primordia (seeds or florets, in order of emergence) are placed at a fixed divergence angle of about 137.508 degrees, which is 360 / phi^2, where phi is the golden ratio. Each new element goes where the existing ones leave the most room, so the angle sets the pattern rather than a fixed grid.

## Why Fibonacci spirals appear

The visible spirals (parastichies) count out as neighboring Fibonacci numbers, such as 34 and 55 or 55 and 89. The reason is that the golden angle has the most irrational continued fraction, [0; 1, 1, 1, ...]. Any rational approximation of the angle (1/3, 2/5, 3/8 of a turn) produces spokes that line up after a few steps, and the packing wastes space. The golden angle never lines up closely, so the seeds stay spread out.

## Fresh angle

Treat the rule as an inhibition-and-placement problem: a new primordium appears at the point of maximum distance from existing ones, weighted by how recently they formed. Then the angle is not pinned in advance. It is what falls out of the placement rule. The prediction that can be tested is about the spacing, not only the angle.

Two predictions to check:

1. Radius grows as the square root of the index: r_n is proportional to sqrt(n), so r_n^2 / n should stay roughly constant across the head.
2. Nearest-neighbor spacing should be nearly uniform across the head, and it should shrink only as the head's own curvature changes.

## Measurements needed to test it

- Photographs of a flat head face, taken straight on, with a scale bar.
- Floret or seed center coordinates, as (x, y) and then (r, theta) about the head center.
- Order of emergence: from the center outward, the index n for each seed.
- Per-seed divergence: theta_n minus theta_(n-1), compared with 137.508.
- Nearest-neighbor distance for each seed, grouped by radius.

A falsifier: if the mean divergence drifts away from 137.5 by more than about one degree over the central third of the head, or if r_n^2 / n trends clearly with n, the simple rule fails for that species.

## Limits

The model is idealized. Real heads are curved, growth is not perfectly simultaneous, and some species use other angles. Any test should say which species and which stage of head development it covers.
