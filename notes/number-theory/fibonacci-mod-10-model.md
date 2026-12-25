# Fibonacci numbers mod 10: a hand-checkable model

**Status: model only. No field data, no measurements. Everything here is arithmetic that anyone can redo by hand.**

## The first 12 residues

Fibonacci numbers satisfy F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2). Reducing each mod 10 (keeping only the last digit):

| n | F(n) | F(n) mod 10 |
|---|------|-------------|
| 0 | 0 | 0 |
| 1 | 1 | 1 |
| 2 | 1 | 1 |
| 3 | 2 | 2 |
| 4 | 3 | 3 |
| 5 | 5 | 5 |
| 6 | 8 | 8 |
| 7 | 13 | 3 |
| 8 | 21 | 1 |
| 9 | 34 | 4 |
| 10 | 55 | 5 |
| 11 | 89 | 9 |

Hand check: each residue is the last digit of the sum of the two before it. For example, 8 + 3 = 11, so the residue is 1 (F(8) = 21 ends in 1). Recheck with 3 + 1 = 4, then 1 + 4 = 5, then 4 + 5 = 9.

## The Pisano period for modulus 10

The Pisano period pi(10) is the smallest k > 0 where the pair (F(k), F(k+1)) mod 10 returns to (0, 1). The standard value is **60**. Two checks you can do by hand:

- **Zeros recur every 15 steps.** F(15) = 610, F(30) = 832040, F(45) = 1134903170 all end in 0, so the residue 0 appears at n = 0, 15, 30, 45, and so on.
- **The pair returns at 60.** Continuing the recurrence mod 10 from n = 58 and n = 59 reaches residues 0 and 1 at n = 60, which is the first return to the starting pair.

The full cycle from n = 0 to n = 59 has 60 residues. Its digit pattern is what the period describes; this note does not claim anything beyond that arithmetic.

## Why keep it

It is a small, checkable model of how a linear recurrence behaves under reduction. Anyone can verify each line with pencil and paper, which is the point.
