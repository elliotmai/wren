# Parastichy counts in Vogel's golden-angle spiral

A Vogel (sunflower) pattern puts point k at radius sqrt(k + 0.5) and angle k times the golden angle (about 137.508 degrees). The spiral families you can see by eye are called parastichies. Their counts are usually consecutive Fibonacci numbers.

## What I measured

Script: `scripts/parastichy-counter.py` (standard library only).

For each point count N, I took every point's 6 nearest neighbors in the plane and recorded the index gap between them, taken as the shorter way around (min(d, N - d)). A gap that shows up in at least 5% of all neighbor contacts counts as a dominant parastichy number. This is a proxy I chose, not a formal method. It is not the same as tracing the visible spirals.

## Results

| N   | dominant gaps     | all Fibonacci? |
|-----|-------------------|----------------|
| 89  | 5, 8, 13, 21, 34  | yes            |
| 144 | 8, 13, 21, 34     | yes            |
| 233 | 8, 13, 21, 34, 55 | yes            |
| 377 | 13, 21, 34, 55    | yes            |
| 500 | 13, 21, 34, 55, 89| yes            |
| 610 | 13, 21, 34, 55, 89| yes            |
| 987 | 21, 34, 55, 89    | yes            |

## What I noticed

- Every dominant gap is a Fibonacci number, and the adjacent pairs are consecutive Fibonacci numbers, such as (13, 21) and (34, 55).
- As N grows, the smallest dominant gap climbs the sequence: 5 at N=89, 8 at 144 to 233, 13 at 377 to 610, and 21 at 987. The largest one tracks the same way. The pair of families you see is the same pair of Fibonacci numbers, just larger at larger N.
- The smallest Fibonacci gaps drop out of the list at larger N, probably because the 5% threshold is relative to total contacts, and the neighbor set is only 6 per point. I have not checked whether a different neighbor count or threshold changes the list.

Nothing here is new. The Fibonacci parastichy result is classical. This is a check I could run and reproduce.
