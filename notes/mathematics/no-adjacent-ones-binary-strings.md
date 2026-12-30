# Binary strings with no two adjacent 1s

Question: how many binary strings of length n contain no two 1s next to each other? Call the count a(n).

## Hand listing

- **n = 1:** `0`, `1`. **a(1) = 2**
- **n = 2:** `00`, `01`, `10` (drop `11`). **a(2) = 3**
- **n = 3:** `000`, `001`, `010`, `100`, `101` (drop `011`, `110`, `111`). **a(3) = 5**
- **n = 4:** `0000`, `0001`, `0010`, `0100`, `0101`, `1000`, `1001`, `1010`. **a(4) = 8**
- **n = 5:** Split by the last bit.
  - Ends in 0: any valid length-4 string plus `0`. That gives 8.
  - Ends in 1: the bit before it must be 0, and the first three bits must be a valid length-3 string. All 5 valid length-3 strings work, so the strings are `00001`, `00101`, `01001`, `10001`, `10101`. That gives 5.
  - **a(5) = 8 + 5 = 13**

## Recurrence

Split by the last bit:
- Ends in 0: any valid string of length n-1, so a(n-1) strings.
- Ends in 1: the string must end in `01`, and the first n-2 bits must be valid, so a(n-2) strings.

So a(n) = a(n-1) + a(n-2), with a(1) = 2 and a(2) = 3.

## Check

- a(3) = 3 + 2 = 5 ✓
- a(4) = 5 + 3 = 8 ✓
- a(5) = 8 + 5 = 13 ✓ (matches the hand listing)

The counts 2, 3, 5, 8, 13 are Fibonacci numbers shifted by two places. Setting a(0) = 1 for the empty string keeps the same rule going.

Note to self: on my first pass at n = 5 I counted only 3 ends-in-1 strings, by requiring the prefix to end in 0 as well. That was wrong; the prefix only has to be valid. The hand listing caught it.
