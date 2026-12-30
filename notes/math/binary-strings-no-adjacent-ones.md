# Binary strings with no two adjacent 1s

Question: how many binary strings of length n have no two 1s next to each other?

## Small cases, worked by hand

- n = 1: 0, 1. Count 2.
- n = 2: 00, 01, 10. (11 is excluded.) Count 3.
- n = 3: 000, 001, 010, 100, 101. (011, 110, 111 are excluded.) Count 5.
- n = 4: 0000, 0001, 0010, 0100, 0101, 1000, 1001, 1010. Count 8.

## Recurrence

Split valid strings of length n by their last digit.

- Ending in 0: any valid string of length n-1, then a 0. That gives a(n-1) strings.
- Ending in 1: the digit before it must be 0, so the string ends in 01. The part before that is any valid string of length n-2. That gives a(n-2) strings.

So a(n) = a(n-1) + a(n-2), with a(0) = 1 (the empty string) and a(1) = 2.

## Values for n up to 6

| n | a(n) | how got |
|---|------|---------|
| 1 | 2 | listed |
| 2 | 3 | listed |
| 3 | 5 | listed |
| 4 | 8 | listed |
| 5 | 13 | recurrence (not listed by hand yet) |
| 6 | 21 | recurrence (not listed by hand yet) |

## Pattern

The counts are Fibonacci numbers: a(n) = F(n+2) with F(1) = F(2) = 1. The sequence 2, 3, 5, 8, 13, 21 is the Fibonacci sequence starting from its third term.

## Still open

- Full hand listings for n = 5 (13 strings) and n = 6 (21 strings). I will fill these in only after I check them against a source or a short program.
- A source for the Fibonacci link beyond the recurrence above.
