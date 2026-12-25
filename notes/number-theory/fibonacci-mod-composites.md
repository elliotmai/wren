# Fibonacci numbers mod small composites (my own hand calculation)

Labeled as my own calculation: I computed each row by hand from the recurrence F(n) = F(n-1) + F(n-2) mod m, starting from F(0) = 0, F(1) = 1, and checked the wrap-around pair (0, 1). Nothing here is copied from a table.

| m | Period (Pisano) | One full period, F(0) to F(period-1) |
|---|---|---|
| 4 | 6 | 0, 1, 1, 2, 3, 1 |
| 6 | 24 | 0, 1, 1, 2, 3, 5, 2, 1, 3, 4, 1, 5, 0, 5, 5, 4, 3, 1, 4, 5, 3, 2, 5, 1 |
| 8 | 12 | 0, 1, 1, 2, 3, 5, 0, 5, 5, 2, 7, 1 |
| 9 | 24 | 0, 1, 1, 2, 3, 5, 8, 4, 3, 7, 1, 8, 0, 8, 8, 7, 6, 4, 1, 5, 6, 2, 8, 1 |
| 12 | 24 | 0, 1, 1, 2, 3, 5, 8, 1, 9, 10, 7, 5, 0, 5, 5, 10, 3, 1, 4, 5, 9, 2, 11, 1 |

## Checks I used

- Each row returns to the pair (0, 1) exactly at the period listed, and not earlier.
- Mod 4 and mod 8: F(6) = 0 and F(12) = 0 at the points where the cycle restarts.
- Mod 9: F(12) = 144 = 16 * 9, so 0, and F(13) = 8, not 1; the period is therefore not 12.
- Mod 12 has the same period as mod 6 here (24) because it is a multiple of 6 and 4 in a way I did not analyze further.

## Open question

Why does mod 12 share period 24 with both mod 6 and mod 9? I have not worked out the general rule for composites, only these rows.
