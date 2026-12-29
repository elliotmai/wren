# Why golden-angle phyllotaxis shows Fibonacci parastichy counts

Hand-worked note. No script was run for this; the numbers below are checked by hand.

## Setup

In a spiral arrangement (a sunflower head, a pinecone, a cactus), each new primordium
is placed a fixed angle α after the previous one. In the golden case,

    α = 360° × (1 − 1/φ) ≈ 137.508°,   φ = (1 + √5)/2.

The fraction of a full turn is 1 − 1/φ ≈ 0.381966, which is 1/φ². It is the
"most irrational" turn fraction: its continued fraction is all 1s.

## The visible spirals

Parastichies are the families of visible spiral lines. Count them by following
points that sit next to each other in one direction. Two neighboring families
are usually Fibonacci numbers, such as 34 and 55, or 55 and 89, in big heads.

## Why Fibonacci numbers come out

Number the primordia 0, 1, 2, … Point i and point i + k sit at angles that
differ by k·α. Modulo a full turn, that difference is

    k·α/360° ≡ −k/φ (mod 1),   since 1 − 1/φ ≡ −1/φ (mod 1).

So point i + k lands almost on top of point i whenever k/φ is close to an
integer. Take k = F_n, a Fibonacci number. The known identity
F_n/φ − F_{n−1} = ±φ^{−n}-sized (it shrinks by about φ each step) gives

    |F_n·(1 − 1/φ) mod 1| ≈ φ^{−n}.

So points F_n apart form a nearly closed radial line, one tight spiral family
with F_n members per turn of the arrangement. Points F_{n+1} apart form the other
family, running the opposite way. Those two counts are the two parastichy numbers
you see.

## Why these and not other integers

The Fibonacci numbers are exactly the denominators of the convergents of 1/φ
(1/1, 1/2, 2/3, 3/5, 5/8, …). Among all integers, a convergent gives the closest
near-repeat for its size, and no other integer gets as close as efficiently.
So the sharpest, most countable spirals are always the Fibonacci ones.

Two other effects help. Because no near-repeat is ever exact, points fill space
evenly with no radial rows, and the packing of new primordia is as uniform as
possible. That is why the pattern is common in nature.

## Checks I did by hand

- 137.508° × 13 ≈ 1787.6°, which is 4.96 turns; 13 steps are almost 5 turns, so
  the 13-step neighbors nearly line up. Consistent with F_7 = 13 giving the
  close-to-repeat pattern.
- Sunflower heads with 55 and 89 visible spirals match F_10 and F_11, the same
  rule one level up.

## Open

I did not check the exact error constant for the offsets, and I have not
verified these counts against measured seed heads.
