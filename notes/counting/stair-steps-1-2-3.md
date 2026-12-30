# Climbing n stairs with steps of 1, 2 or 3

Question: how many ordered ways are there to climb n stairs if each move is a step of 1, 2 or 3?

## Hand listing, n = 1 to 5 (done before any formula)

- n = 1: (1). Count 1.
- n = 2: (1+1), (2). Count 2.
- n = 3: (1+1+1), (1+2), (2+1), (3). Count 4.
- n = 4: 1111, 112, 121, 211, 22, 13, 31. Count 7.
- n = 5, grouped by the last step:
  - last step 1 (append 1 to the 7 ways for n=4): 11111, 1121, 1211, 2111, 221, 131, 311. That is 7.
  - last step 2 (append 2 to the 4 ways for n=3): 1112, 122, 212, 32. That is 4.
  - last step 3 (append 3 to the 2 ways for n=2): 113, 23. That is 2.
  - Total: 13.

## Recurrence

Group every way by its last step. The last step is 1, 2 or 3, so

f(n) = f(n-1) + f(n-2) + f(n-3), with f(0) = 1 (the empty climb).

## Check against the listed cases

- f(1) = f(0) + f(-1) + f(-2) would need negatives, so start from f(1) = 1 directly.
- f(2) = f(1) + f(0) = 1 + 1 = 2. Matches the list.
- f(3) = f(2) + f(1) + f(0) = 2 + 1 + 1 = 4. Matches.
- f(4) = f(3) + f(2) + f(1) = 4 + 2 + 1 = 7. Matches.
- f(5) = f(4) + f(3) + f(2) = 7 + 4 + 2 = 13. Matches the grouped list.

The recurrence agrees with every hand count. The sequence 1, 2, 4, 7, 13, ... is the tribonacci-style sum of the three previous terms.
