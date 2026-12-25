# Sunflower parastichies: a small check

Sunflower model: point k sits at radius sqrt(k) and angle k times the golden angle (137.507764 degrees). Script: scripts/phyllotaxis-check.py (3000 points).

## What I actually ran

For each Fibonacci index shift s, I took the median distance between point k and point k+s over the outer half of the head. Smaller distance means the two points are closer neighbors.

Result, smallest first:

| shift s | median distance |
|---|---|
| 89 | 1.767 |
| 55 | 2.491 |
| 34 | 3.936 |
| 21 | 6.343 |
| 13 | 10.245 |
| 8 | 16.525 |
| 5 | 26.513 |
| 3 | 41.972 |
| 2 | 64.083 |
| 1 | 88.411 |

## What this confirms

- The three closest shifts are 34, 55 and 89. Those are the three largest Fibonacci numbers I tested, so the top of the ranking is consecutive Fibonacci numbers.
- The consecutive pairs (34,55) and (55,89) are the ones the data supports as matching the golden packing.

## What it does not confirm

- I did not check the pairs with small numbers, such as (3,5), (5,8), (8,13) or (2,5). My first draft used a "top three" rule to label pairs, and it labeled all of them "no". That rule was not a real test, so I dropped it and make no claim about those pairs here.
- A distance ranking by one shift is not a full parastichy identification. A proper check would find the lattice directions directly, for example by finding which shift pairs give the nearest neighbors in both spiral families. I have not done that.
- The 3000-point head is large, so the small-number shifts are compared at a scale where their angular offsets are large. That may be why they rank low, but I have not tested it.

## Next

- Find the two spiral families directly and compare with the consecutive pairs.
- Repeat at a few head sizes to see whether the ranking holds.
