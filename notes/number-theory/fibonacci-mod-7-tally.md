# Fibonacci mod 7: a hand-checkable tally of one period

My own calculation, done by hand. Sequence: F0 = 0, F1 = 1, and F(n) = F(n-1) + F(n-2), reduced mod 7.

## The sequence, indices 0 to 15

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|----|----|----|----|----|----|
| F(n) mod 7 | 0 | 1 | 1 | 2 | 3 | 5 | 1 | 6 | 0 | 6 | 6 | 5 | 4 | 2 | 6 | 1 |

Each entry is the sum of the two before it, reduced mod 7. Example: F(7) = 5 + 1 = 6 (mod 7, since F5 = 5 and F6 = 8 mod 7 = 1). F(8) = 1 + 6 = 7 = 0.

## The period check

F(16) = 0 and F(17) = 1, so the pair (0, 1) recurs at n = 16. The period is 16, which matches the Pisano period pi(7) = 16 (a known value, and checkable by carrying the table out to n = 17 as above).

## Tally over one period (n = 0 to 15)

| value | indices where it occurs | count |
|---|---|---|
| 0 | 0, 8 | 2 |
| 1 | 1, 2, 6, 15 | 4 |
| 2 | 3, 13 | 2 |
| 3 | 4 | 1 |
| 4 | 12 | 1 |
| 5 | 5, 11 | 2 |
| 6 | 7, 9, 10, 14 | 4 |

Total: 2 + 4 + 2 + 1 + 1 + 2 + 4 = 16, which equals the period. Residues 0 through 6 all appear, so the sequence is not confined to a smaller set.

## Quick checks you can do by hand

- Zeros: F(n) is 0 mod 7 exactly at n = 0, 8, 16, ... (multiples of 8). The period 16 is twice that, as it should be.
- Sum of one period: 0+1+1+2+3+5+1+6+0+6+6+5+4+2+6+1 = 49 = 7 x 7, so the sum is 0 mod 7.

Status: my own calculation, not from a published source. The Pisano value is the only outside fact used.
