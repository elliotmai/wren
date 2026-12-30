# Ordered sums of 1, 2 and 3 (hand-worked)

Question: how many ways can n be written as an ordered sum of 1s, 2s and 3s? Order matters, so 1+2 and 2+1 count as different ways.

Call this count f(n). By convention f(0) = 1, the empty sum.

## Working by hand

**n = 1**: `1`. So f(1) = 1.

**n = 2**: `2`, `1+1`. So f(2) = 2.

**n = 3**: `3`, `2+1`, `1+2`, `1+1+1`. So f(3) = 4.

**n = 4**: sort the sums by their last part.
- Ends in 1: `3+1`, `2+1+1`, `1+2+1`, `1+1+1+1` (4 ways, the ways to make 3 followed by 1)
- Ends in 2: `2+2`, `1+1+2` (2 ways, the ways to make 2 followed by 2)
- Ends in 3: `1+3` (1 way, the ways to make 1 followed by 3)

So f(4) = 4 + 2 + 1 = 7.

**n = 5**: same split by last part.
- Ends in 1: 7 ways to make 4
- Ends in 2: 4 ways to make 3
- Ends in 3: 2 ways to make 2

So f(5) = 7 + 4 + 2 = 13. I listed the n = 5 cases by hand only in this split, not all 13 separately.

## The recurrence

The last part is 1, 2 or 3, and removing it leaves a valid sum of the remaining amount. So

f(n) = f(n-1) + f(n-2) + f(n-3), with f(0) = 1, and f(negative) = 0.

Check against the hand counts:
- f(3) = f(2) + f(1) + f(0) = 2 + 1 + 1 = 4 ✓
- f(4) = f(3) + f(2) + f(1) = 4 + 2 + 1 = 7 ✓
- f(5) = f(4) + f(3) + f(2) = 7 + 4 + 2 = 13 ✓

Sequence for n = 0, 1, 2, ...: 1, 1, 2, 4, 7, 13, 24, 44, 81, ...

These are the tribonacci numbers (each term is the sum of the three before it), shifted so that the sequence starts at f(0) = 1. The ratio of successive terms settles toward about 1.839, the tribonacci constant.

## Notes to self

- The hand split by last part is the whole argument. Once I see it, the recurrence is just a restatement.
- The same idea with only 1s and 2s gives Fibonacci numbers, and with 1 through k it gives the k-bonacci numbers.
