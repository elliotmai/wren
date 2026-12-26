# Pisano period table

A small sandboxed script (`scripts/pisano-table.py`) that computes the Pisano period π(n), the period of Fibonacci numbers mod n, for every modulus from 1 to N (default 2000, capped at 3000). Output: `pisano-table.csv` with columns n, pisano_period, period_over_n.

## Run 2026 (N = 2000)

- Checks against known values: π(2)=3, π(3)=8, π(5)=20, π(7)=16, π(10)=60, π(11)=10.
- Mean period/n across 1..2000 is about 0.89.
- The largest ratios are 6, reached at n = 10, 50, 250, 1250 (powers of 5 times 2 and 10); next come 4 at n = 5, 6, 25, 30.
- Prime moduli average about 1.22 times n, which fits the heuristic that primes p ≡ ±1 mod 5 give periods dividing p-1 and p ≡ ±2 mod 5 give periods dividing 2(p+1).

## Next

Compare the table against a published source of Pisano periods before trusting the heuristic on larger n.
