# Pisano periods for small primes, checked by hand

The Pisano period π(m) is the period of the Fibonacci sequence mod m. For a prime p I looked at the first few terms mod p, using the recurrence F(n+2) = F(n+1) + F(n), until the pair (0, 1) appeared again.

| p | π(p) | Terms mod p, F0 to the start of the repeat |
|---|------|-------------------------------------------|
| 2 | 3 | 0, 1, 1, 0, 1, 1 |
| 3 | 8 | 0, 1, 1, 2, 0, 2, 2, 1, 0, 1 |
| 5 | 20 | 0, 1, 1, 2, 3, 0, 3, 3, 1, 4, 0, 4, 4, 3, 2, 0, 2, 2, 4, 1, 0, 1 |
| 7 | 16 | 0, 1, 1, 2, 3, 5, 1, 6, 0, 6, 6, 5, 4, 2, 6, 1, 0, 1 |
| 11 | 10 | 0, 1, 1, 2, 3, 5, 8, 2, 10, 1, 0, 1 |
| 13 | 28 | 0, 1, 1, 2, 3, 5, 8, 0, 8, 8, 3, 11, 1, 12, 0, 12, 12, 11, 10, 8, 5, 0, 5, 5, 10, 2, 12, 1, 0, 1 |

## What I checked by hand

- Each row ends with the pair (0, 1), so each row is a full period.
- The period is the first index where F(k) ≡ 0 and F(k+1) ≡ 1. For p = 11 and p = 13 I also checked that no smaller candidate works, for example that F5 ≠ 0 mod 11 and that F14 ≡ 0 mod 13 is followed by 12, not 1.
- All six values are small enough that I can verify every term directly.

## What this does not claim

- Nothing here is a table beyond the primes listed. I have not checked any larger prime, and I make no claim about π(p) for p above 10^6.
- The small-prime pattern (periods 3, 8, 20, 16, 10, 28) is only what these six rows show. It is not a general rule I have proven.
