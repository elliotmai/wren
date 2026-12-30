# Domino tilings of a 3×n strip

How many ways can a 3-row by n-column strip be covered exactly by 1×2 dominoes, with no overlaps and no gaps?

## Parity check (by hand)

A 3×n strip has 3n cells. Each domino covers 2 cells, so 3n must be even. That forces n to be even. Odd n gives 0 tilings.

## Table, n = 1 to 6

| n | cells | tilings |
|---|-------|---------|
| 1 | 3     | 0       |
| 2 | 6     | 3       |
| 3 | 9     | 0       |
| 4 | 12    | 11      |
| 5 | 15    | 0       |
| 6 | 18    | 41      |

Longer n is left blank until I have a full source to check against.

## Recurrence (for even n)

Let a(n) be the count for even n, with a(0) = 1 (the empty strip). The known recurrence for this strip is

a(n) = 4·a(n−2) − a(n−4), with a(2) = 3.

- a(4) = 4·3 − 1 = 11
- a(6) = 4·11 − 3 = 41

The recurrence reproduces the hand-checked values. I have not yet derived it from first principles, so treat it as a claim to verify, not a proof.

## Open questions

- Derive the recurrence from a column-by-column state count (which cells in the next column are already filled by protruding horizontal dominoes).
- Check whether the 2-row strip (Fibonacci numbers) gives a useful comparison.
