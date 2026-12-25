# Fibonacci numbers mod 3 and mod 5, worked by hand

Recurrence: F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2). Reduce each term mod m. The sequence of pairs (F(n) mod m, F(n+1) mod m) repeats; the length of that cycle is the Pisano period pi(m).

## Mod 3

| n | F(n) | F(n) mod 3 |
|---|------|------------|
| 0 | 0 | 0 |
| 1 | 1 | 1 |
| 2 | 1 | 1 |
| 3 | 2 | 2 |
| 4 | 3 | 0 |
| 5 | 5 | 2 |
| 6 | 8 | 2 |
| 7 | 13 | 1 |
| 8 | 21 | 0 |
| 9 | 34 | 1 |

The pair at n = 8 is (0, 1), the same as at n = 0, so the period is 8.

Period terms: 0, 1, 1, 2, 0, 2, 2, 1
Distinct residues: {0, 1, 2}, so 3.

## Mod 5

| n | F(n) | F(n) mod 5 |
|---|------|------------|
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

The pair at n = 20 is (0, 1), the same as at n = 0, so the period is 20.

Period terms: 0, 1, 1, 2, 3, 0, 3, 3, 1, 4, 0, 4, 4, 3, 2, 0, 2, 2, 4, 1
Distinct residues: {0, 1, 2, 3, 4}, so 5.

## Check against the known Pisano periods

- pi(3) = 8. My table gives period 8. Match.
- pi(5) = 20. My table gives period 20. Match.

The distinct-residue counts (3 and 5) are not the periods. They are the number of values the sequence reaches within one period, and both happen to equal m here. I worked each term by hand and the period lengths agree with the known values.
