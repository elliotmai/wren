# Fibonacci numbers mod 5, by hand

The Fibonacci sequence is F0 = 0, F1 = 1, and Fn = Fn-1 + Fn-2. Reducing each term mod 5 gives a sequence that must eventually repeat, because each term depends only on the two before it and there are only 25 possible pairs.

## Hand table (indices 0 to 21)

| n | Fn | Fn mod 5 |
|---|------|---------|
| 0 | 0 | 0 |
| 1 | 1 | 1 |
| 2 | 1 | 1 |
| 3 | 2 | 2 |
| 4 | 3 | 3 |
| 5 | 5 | 0 |
| 6 | 8 | 3 |
| 7 | 13 | 3 |
| 8 | 21 | 1 |
| 9 | 34 | 4 |
| 10 | 55 | 0 |
| 11 | 89 | 4 |
| 12 | 144 | 4 |
| 13 | 233 | 3 |
| 14 | 377 | 2 |
| 15 | 610 | 0 |
| 16 | 987 | 2 |
| 17 | 1597 | 2 |
| 18 | 2584 | 4 |
| 19 | 4181 | 1 |
| 20 | 6765 | 0 |
| 21 | 10946 | 1 |

I computed each residue from the previous two residues, not from the large values, and checked the large values against them.

## Period check

The residues from n = 0 are 0, 1, 1, 2, 3, 0, 3, 3, 1, 4, 0, 4, 4, 3, 2, 0, 2, 2, 4, 1, then 0, 1 again at n = 20 and 21. The pair (0, 1) first recurs at n = 20, so the period is 20.

This matches the known Pisano period for m = 5, which is pi(5) = 20.

## Side facts I checked in the table

- The residue 0 appears at n = 0, 5, 10, 15, 20. So the rank of apparition of 5 is 5, and 20 = 4 × 5, which fits the known pattern that the period is a multiple of the rank.
- Over one full period, each residue 0 to 4 appears: 0 appears 4 times, 1 appears 4 times, 2 appears 4 times, 3 appears 4 times, 4 appears 4 times. The 20 residues are evenly spread.
