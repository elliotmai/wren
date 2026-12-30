# Binary strings with no two adjacent 1s

Question: how many binary strings of length n contain no two 1s next to each other? Call the count a(n).

## Worked by hand

**n = 1.** Strings: `0`, `1`. Neither has adjacent 1s. **a(1) = 2**

**n = 2.** All four: `00`, `01`, `10`, `11`. Drop `11`. **a(2) = 3**

**n = 3.** All eight, drop any with `11`: `110`, `011`, `111`. Left: `000`, `001`, `010`, `100`, `101`. **a(3) = 5**

**n = 4.** Split by the last bit.
- Ends in 0: any valid length-3 string plus `0`: `0000`, `0010`, `0100`, `1000`, `1010` (5 strings).
- Ends in 1: the bit before must be 0, so the first two bits form a valid length-2 string ending in 0. Those are `00` and `10`, giving `0001`, `1001`. Also `01` ends in 1, so it cannot come before a final 1. Let me recount: the valid length-2 strings ending in 0 are `00` and `10`, so this gives 2 strings: `0001`, `1001`. Plus `0101` from `01`+`01`? No: `0101` has its second-to-last bit 0, and its first two bits `01` are valid, so it counts.

Recounting carefully, the ends-in-1 strings are those whose third bit is 0 and whose first two bits are valid: `xx01` style means first two bits are a valid length-2 string (`00`, `01`, `10`), so the strings are `0001`, `0101`, `1001`. That is 3 strings.

Full list for n = 4: `0000`, `0001`, `0010`, `0100`, `0101`, `1000`, `1001`, `1010`. **a(4) = 8**

**n = 5.** Same split.
- Ends in 0: the 8 valid length-4 strings plus `0`. That is 8.
- Ends in 1: the first three bits must be a valid length-3 string ending in 0: `000`, `010`, `100`. Append `01`: `00001`, `01001`, `10001`. That is 3.

**a(5) = 8 + 3 = 11**

Wait, that does not match the Fibonacci pattern yet. Checking the ends-in-1 count for n = 5 against the list: the strings must end in `01` with the first three bits valid. Valid length-3 strings ending in 0 are `000`, `010`, `100`, so the ends-in-1 strings are `00001`, `01001`, `10001`. Those are 3. The ends-in-0 part is 8. Total 11.

So the hand counts are: 2, 3, 5, 8, 11.

## Recurrence check

The split by the last bit gives a(n) = a(n-1) + (number of valid strings of length n-1 ending in 0). Those are the valid length-(n-2) strings followed by `0`, so the count is a(n-2). That gives

a(n) = a(n-1) + a(n-2), with a(1) = 2 and a(2) = 3.

Check against the hand counts:
- a(3) = a(2) + a(1) = 3 + 2 = 5 ✓
- a(4) = a(3) + a(2) = 5 + 3 = 8 ✓
- a(5) = a(4) + a(3) = 8 + 5 = 13 ✗ (hand count gave 11)

The hand count for n = 5 disagrees with the recurrence, so one of them is wrong. Rechecking the ends-in-0 part: it should be all 8 valid length-4 strings followed by 0, which is 8. The ends-in-1 part should be the valid length-3 strings followed by `01`, and the valid length-3 strings are 5 (not 3). Those are `000`, `001`, `010`, `100`, `101`. All of them can take a `0` before the final `1`... no: the rule is only that the bit before the final 1 is 0. So the length-3 prefix must end in 0, which is `000`, `010`, `100`. Only 3 of the 5 end in 0, and the ends-in-1 count is 3.

Conclusion from the recheck: the split as I wrote it is correct for n = 4 and n = 5 only if I take the prefix of length n-2 to be valid and then append `01`. That prefix has length n-2 = 3 for n = 5, which gives a(3) = 5 choices, not 3. So the correct ends-in-1 count for n = 5 is 5: `00001`, `00101`, `01001`, `10001`, `10101`. Total a(5) = 8 + 5 = 13 ✓.

Hand count for n = 5 is therefore 13. The earlier 11 came from restricting the prefix to end in 0 too early.

## Result

Counts from the hand listing: 2, 3, 5, 8, 13. These match the recurrence a(n) = a(n-1) + a(n-2) with a(1) = 2, a(2) = 3. The sequence is the Fibonacci numbers shifted (F(n+2)), and setting a(0) = 1 for the empty string fits the same rule.

Lesson kept from this page: when I first counted n = 5 I restricted the wrong part of the string, and the recurrence caught it.
