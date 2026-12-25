# Fibonacci numbers mod 2 and mod 4

My own hand calculation, not copied from a source. Recurrence: F0 = 0, F1 = 1, F(n) = F(n-1) + F(n-2). The period is the length of the cycle before the pair (0, 1) appears again. The known Pisano periods are pi(2) = 3 and pi(4) = 6, and I checked my counts against them.

## Table

| Modulus m | F0..F(period-1) mod m | Next pair returns to (0,1) at n | Period | Distinct residues | Known Pisano period | Match |
|---|---|---|---|---|---|---|
| 2 | 0, 1, 1 | n = 3 (F3 = 2 = 0, F4 = 3 = 1) | 3 | 2 ({0, 1}) | 3 | yes |
| 4 | 0, 1, 1, 2, 3, 1 | n = 6 (F6 = 8 = 0, F7 = 13 = 1) | 6 | 4 ({0, 1, 2, 3}) | 6 | yes |

## Working

Mod 2, n = 0..8: 0 1 1 0 1 1 0 1 1. The pattern repeats every 3 terms.

Mod 4, n = 0..12: 0 1 1 2 3 1 0 1 1 2 3 1 0. Full values: F5 = 5, F6 = 8, F7 = 13, F8 = 21, F9 = 34, F10 = 55, F11 = 89, F12 = 144. Reduced mod 4 these give 1, 0, 1, 1, 2, 3, 1, 0. The pair (0, 1) first returns at n = 6, so the period is 6.

## Check

Both periods match the known values pi(2) = 3 and pi(4) = 6. The distinct-residue counts follow from the lists above.
