# Residues visited by a Fibonacci-like recurrence mod a small prime

Status: my own hand calculation. I did not consult any published source, table or software. I checked the counts with the totals below.

## Setup

Recurrence: x(n+2) = x(n+1) + x(n) (mod p). A seed is the pair (x0, x1). The state of the system is the pair (x(n), x(n+1)), and it moves by (a, b) -> (b, a+b). There are p^2 states. The zero state (0,0) is fixed. The other states fall into cycles (orbits).

"Distinct residues visited" means how many different values appear among x0, x1, x2, ... for one seed. Since the state cycles, this is the number of different values in one full orbit.

## p = 2

Nonzero states: (0,1), (1,0), (1,1). They form one cycle of length 3:
(0,1) -> (1,1) -> (1,0) -> (0,1).

Sequence from (0,1): 0,1,1,0,1,1,... Values: {0,1}.

| Seed class | Seeds | Distinct residues |
|---|---|---|
| (0,0) | 1 | 1 |
| nonzero, on the 3-cycle | 3 | 2 |

Check: 1 + 3 = 4 = 2^2.

## p = 3

Nonzero states: 8. They form one cycle of length 8 (the Pisano period of 3 is 8):
(0,1),(1,1),(1,2),(2,0),(0,2),(2,2),(2,1),(1,0), back to (0,1).

Sequence from (0,1): 0,1,1,2,0,2,2,1,0,... Values: {0,1,2}.

| Seed class | Seeds | Distinct residues |
|---|---|---|
| (0,0) | 1 | 1 |
| nonzero, on the 8-cycle | 8 | 3 |

Check: 1 + 8 = 9 = 3^2.

## p = 5

The cycle through (0,1) has length 20 (Pisano period of 5). Its states, as (x(n), x(n+1)), are:
(0,1),(1,1),(1,2),(2,3),(3,0),(0,3),(3,3),(3,1),(1,4),(4,0),(0,4),(4,4),(4,3),(3,2),(2,0),(0,2),(2,2),(2,4),(4,1),(1,0).

Sequence from (0,1): 0,1,1,2,3,0,3,3,1,4,0,4,4,3,2,0,2,2,4,1,... Values: {0,1,2,3,4}.

The remaining nonzero states form a second cycle of length 4:
(1,3) -> (3,4) -> (4,2) -> (2,1) -> (1,3).

Sequence from (1,3): 1,3,4,2,1,3,4,2,... Values: {1,2,3,4}. No zero appears.

| Seed class | Seeds | Distinct residues |
|---|---|---|
| (0,0) | 1 | 1 |
| on the 4-cycle (no zero) | 4 | 4 |
| on the 20-cycle | 20 | 5 |

Check: 1 + 4 + 20 = 25 = 5^2.

## Pattern so far

- The zero seed always gives 1 residue.
- For p = 2, 3, 5, the nonzero states split into cycles. Every seed on a cycle that contains 0 sees all p residues, and the one seed class that avoids 0 sees one fewer value at p = 5.
- Open question for later: does a cycle that avoids 0 always exist for larger primes, and what are its values? I have not checked p = 7 by hand yet.
