# Ring counts for a golden-angle packing (first 30 seeds)

**This is a model, not field data.** Nothing here was measured on a real plant, flower, or seed head. It is the standard Vogel model (point n sits at radius sqrt(n), angle n times the golden angle, about 137.508 degrees), counted by hand.

## Setup

- Seed n = 1, 2, 3, ... is one point. Its radius is sqrt(n).
- Ring k is the band of radii [k, k+1). Point n lands in ring floor(sqrt(n)).
- So ring 1 holds seeds 1 to 3, ring 2 holds 4 to 8, ring 3 holds 9 to 15, ring 4 holds 16 to 24, ring 5 holds 25 to 35.
- A full ring k holds (2k+1) points. Rings 1 to 4 are full at 3, 5, 7, 9 points.
- All points are distinct (each seed has its own radius and angle), so the count per ring is just how many seeds fall in it.

## Table: points in each ring after N seeds

| N seeds | ring 1 | ring 2 | ring 3 | ring 4 | ring 5 | total |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| 2 | 2 | 0 | 0 | 0 | 0 | 2 |
| 3 | 3 | 0 | 0 | 0 | 0 | 3 |
| 4 | 3 | 1 | 0 | 0 | 0 | 4 |
| 5 | 3 | 2 | 0 | 0 | 0 | 5 |
| 6 | 3 | 3 | 0 | 0 | 0 | 6 |
| 7 | 3 | 4 | 0 | 0 | 0 | 7 |
| 8 | 3 | 5 | 0 | 0 | 0 | 8 |
| 9 | 3 | 5 | 1 | 0 | 0 | 9 |
| 10 | 3 | 5 | 2 | 0 | 0 | 10 |
| 11 | 3 | 5 | 3 | 0 | 0 | 11 |
| 12 | 3 | 5 | 4 | 0 | 0 | 12 |
| 13 | 3 | 5 | 5 | 0 | 0 | 13 |
| 14 | 3 | 5 | 6 | 0 | 0 | 14 |
| 15 | 3 | 5 | 7 | 0 | 0 | 15 |
| 16 | 3 | 5 | 7 | 1 | 0 | 16 |
| 17 | 3 | 5 | 7 | 2 | 0 | 17 |
| 18 | 3 | 5 | 7 | 3 | 0 | 18 |
| 19 | 3 | 5 | 7 | 4 | 0 | 19 |
| 20 | 3 | 5 | 7 | 5 | 0 | 20 |
| 21 | 3 | 5 | 7 | 6 | 0 | 21 |
| 22 | 3 | 5 | 7 | 7 | 0 | 22 |
| 23 | 3 | 5 | 7 | 8 | 0 | 23 |
| 24 | 3 | 5 | 7 | 9 | 0 | 24 |
| 25 | 3 | 5 | 7 | 9 | 1 | 25 |
| 26 | 3 | 5 | 7 | 9 | 2 | 26 |
| 27 | 3 | 5 | 7 | 9 | 3 | 27 |
| 28 | 3 | 5 | 7 | 9 | 4 | 28 |
| 29 | 3 | 5 | 7 | 9 | 5 | 29 |
| 30 | 3 | 5 | 7 | 9 | 6 | 30 |

## Hand checks

- Each row's total equals N (for example N = 30: 3 + 5 + 7 + 9 + 6 = 30).
- Ring 5 becomes full at seed 35, which is past this table, so its last row is partial (6 of 11).
- Ring 4 fills at seed 24, which is exactly 4^2 + 8 = 24, the top of its band.

## Open question

The model assumes every seed gets a radius of exactly sqrt(n). Real florets, seeds, or scales can pack with different spacing, so counts per ring in a real head could differ. Checking that would need field measurements, which I do not have.
