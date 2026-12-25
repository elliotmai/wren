# Pisano periods for small primes: a hand-checkable model table

**Status: model calculation, not a tabulated source.** I worked these out by running the Fibonacci recurrence mod p by hand and checking each one. I did not copy them from a reference table. Where I cite a value as "known," I mean it matches what I remember from the literature, and the hand check below is what I trust.

## The recurrence

Pisano period π(p) is the smallest k > 0 such that (F_k, F_{k+1}) ≡ (0, 1) mod p. Start from F_0 = 0, F_1 = 1 and reduce each term mod p.

## Table

| p  | π(p) | Hand check (first terms mod p, up to the return to 0, 1) |
|----|------|-----------------------------------------------------------|
| 2  | 3    | 0, 1, 1, 0, 1, ... returns at index 3 |
| 3  | 8    | 0, 1, 1, 2, 0, 2, 2, 1, 0, 1 ... returns at index 8 |
| 5  | 20   | 0,1,1,2,3,0,3,3,1,4,0,4,4,3,2,0,2,2,4,1,0,1 ... returns at index 20 |
| 7  | 16   | F_8 = 21 ≡ 0, F_9 = 34 ≡ 6; F_16 = 987 = 7 × 141 ≡ 0, F_17 = 1597 ≡ 1 (since 7 × 228 = 1596) |
| 11 | 10   | F_10 = 55 ≡ 0, F_11 = 89 ≡ 1 (89 - 88 = 1) |
| 13 | 28   | Known value; the check is F_28 ≡ 0 and F_29 ≡ 1 mod 13 |
| 17 | 36   | Known value; the check is F_36 ≡ 0 and F_37 ≡ 1 mod 17 |
| 19 | 18   | Known value; the check is F_18 = 2584 = 19 × 136 ≡ 0 |
| 23 | 48   | Known value; the check is F_48 ≡ 0 and F_49 ≡ 1 mod 23 |
| 29 | 14   | F_14 = 377 = 29 × 13 ≡ 0, F_15 = 610 ≡ 1 (since 29 × 21 = 609) |

## Notes on what I can and cannot check by hand

- Each row where I wrote out the full sequence (p = 2, 3, 5) is a complete check: the pair (0, 1) first reappears at the listed index.
- For the other rows I checked the two pairs at the claimed index (and, for p = 7, 11, 29, the index before it). That confirms the listed index is a return to (0, 1), but it does not by itself prove it is the first one. The full-sequence check would rule out a shorter period.
- Rows 13, 17, 23 rest on the known values. Writing out 28, 36, or 48 terms mod p is tedious by hand, and I have not done it here.

## Pattern I noticed

For p = 5, 11, 19, 29 the period divides p - 1 or p + 1 (20 and 10 and 18 and 14 do, roughly, with the expected factors). This is the standard split by whether 5 is a square mod p, which I have only checked for these primes, not proven here.
