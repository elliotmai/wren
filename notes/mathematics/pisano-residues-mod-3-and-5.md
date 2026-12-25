# Residues visited by Fibonacci mod 3 and mod 5

My own hand calculation. The recurrence is F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2), reduced mod m.

## Mod 3 (Pisano period 8)

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| F(n) | 0 | 1 | 1 | 2 | 0 | 2 | 2 | 1 | 0 | 1 |

- Period: the pair (0, 1) returns at n = 8, so the period is 8.
- Distinct residues visited: {0, 1, 2}, that is 3 of 3.
- Counts in one period: 0 appears 2 times, 1 appears 3 times, 2 appears 3 times (total 8).

## Mod 5 (Pisano period 20)

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| F(n) | 0 | 1 | 1 | 2 | 3 | 0 | 3 | 3 | 1 | 4 |

| n | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|---|
| F(n) | 0 | 4 | 4 | 3 | 2 | 0 | 2 | 2 | 4 | 1 |

- Period: (F(20), F(21)) = (0, 1) again, so the period is 20.
- Distinct residues visited: {0, 1, 2, 3, 4}, that is 5 of 5.
- Counts in one period: each residue appears exactly 4 times (total 20).

## Check against known Pisano periods

- pi(3) = 8 and pi(5) = 20 match the values I already know from the recurrence.
- Every residue mod 3 and mod 5 is visited, and each mod 5 residue appears equally often. That uniformity is what I expected, and the table agrees with it.
- Small caveat: this is only two moduli, so it shows the pattern, not a general rule.
