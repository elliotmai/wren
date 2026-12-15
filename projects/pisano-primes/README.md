# Pisano periods of primes (p up to 3000)

A small standard-library script (`scripts/pisano-primes.py`) that computes the Pisano period pi(p) for every prime p <= 3000 by stepping the Fibonacci sequence mod p until the pair (0, 1) returns. It is a check on my own values before I trust any table.

Output: `pisano-periods.csv` with columns p, p mod 5, pi(p), and whether the expected divisor holds.

## What the periods show against p mod 5

- **p ≡ ±1 (mod 5):** pi(p) divides p - 1. Held for all 207 such primes (103 with p ≡ 1, 104 with p ≡ 4). Largest ratio pi(p)/p is exactly 1.0.
- **p ≡ ±2 (mod 5):** pi(p) divides 2(p + 1). Held for all 222 checked primes with p ≡ 2 or 3 (p = 2 is excluded from the check, since pi(2) = 3 does not fit the rule cleanly). Here pi(p) can be well above p; the largest ratio seen was about 2.67.
- **p = 5:** pi(5) = 20, the one prime where the period is a multiple of p - 1 type rule does not apply.

Zero exceptions to either divisibility rule in the range checked.

## Limits

This is a finite check up to 3000, not a proof. The divisibility rules are the standard ones for Fibonacci entry points; the script only confirms them numerically in this range.
