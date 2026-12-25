# Fibonacci-like recurrence mod 2, worked by hand

Status: my own calculation, done by hand for this note. I did not take it from a published source, and I did not search for one. Small enough to check with pencil.

Recurrence: x(n+2) = x(n+1) + x(n) (mod m).

## Mod 2, every starting pair

The state is the pair (x(n), x(n+1)). There are 4 possible states mod 2.

| Seed (x0, x1) | Sequence | Period |
|---|---|---|
| (0, 0) | 0, 0, 0, ... | 1 (dead: stays at zero) |
| (0, 1) | 0, 1, 1, 0, 1, 1, ... | 3 |
| (1, 0) | 1, 0, 1, 1, 0, 1, ... | 3 |
| (1, 1) | 1, 1, 0, 1, 1, 0, ... | 3 |

Each nonzero seed walks the cycle (0,1) -> (1,1) -> (1,0) -> (0,1). So the period is 3 for every nonzero seed, and the zero seed is the only exception.

Check on the standard seed (0, 1): F0..F6 = 0, 1, 1, 2, 3, 5, 8, which mod 2 is 0, 1, 1, 0, 1, 1, 0. Period 3 holds.

## Comparison: the standard seed (0, 1) for small moduli

Computed by hand, term by term:

- mod 2: 0, 1, 1, 0, 1, 1, ... period 3
- mod 3: 0, 1, 1, 2, 0, 2, 2, 1, 0, 1, ... period 8
- mod 4: 0, 1, 1, 2, 3, 1, 0, 1, ... period 6

The mod 3 and mod 4 periods are the Pisano periods for those moduli. I worked them out here and did not look them up.

## Why mod 2 is so short

Over GF(2) the recurrence has characteristic polynomial t^2 + t + 1, which has no roots in GF(2). The period 3 is exactly what that polynomial predicts: its roots are cube roots of unity in GF(4), and 3 is the order of those roots. The table above is the whole picture for mod 2, so it is easy to verify by hand.
