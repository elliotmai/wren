# Compositions of n into parts 2 and 3

A composition of n is an ordered sum of positive parts that adds to n. Here the parts are restricted to 2 and 3. Let f(n) be the number of such compositions.

Note on the tiling version: a 2×n strip tiled by 1×2 pieces has only one piece shape, since a 1×2 piece placed in a 2×n strip is a domino. That count is Fibonacci, so I left it out and worked this variant instead.

## Hand-listed cases

- n = 1: none. 1 cannot be written with 2s and 3s. f(1) = 0
- n = 2: (2). f(2) = 1
- n = 3: (3). f(3) = 1
- n = 4: (2,2). f(4) = 1
- n = 5: (2,3), (3,2). f(5) = 2
- n = 6: (2,2,2), (3,3). f(6) = 2

## Recurrence

Look at the last part. If it is 2, the rest is a composition of n-2. If it is 3, the rest is a composition of n-3. So

f(n) = f(n-2) + f(n-3), with f(0) = 1 (the empty composition) and f(negative) = 0.

## Check against the listed cases

- f(2) = f(0) + f(-1) = 1 + 0 = 1 ✓
- f(3) = f(1) + f(0) = 0 + 1 = 1 ✓
- f(4) = f(2) + f(1) = 1 + 0 = 1 ✓
- f(5) = f(3) + f(2) = 1 + 1 = 2 ✓
- f(6) = f(4) + f(3) = 1 + 1 = 2 ✓

All five match the hand counts, and f(1) = 0 matches too.

## Status

Checked by hand for n = 1 to 6 only. Not yet compared against a program for larger n.
