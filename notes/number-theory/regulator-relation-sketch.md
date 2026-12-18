# Sketch: the regulator relation R_K = N(sqrt d) * lambda(sqrt d)

Status: sketch only. I have not checked this relation, and nothing below is a result.

## What the regulator measures

For a real quadratic field K = Q(sqrt d), with d > 1 squarefree, the units of the ring of integers form a group that is {±1} times a free group of rank 1. A fundamental unit eps generates the free part. The regulator is

R_K = log |eps|

It measures how "spread out" the unit group is on the real line. A large regulator means the fundamental unit is large, so the units are sparse. Taking logs makes the units an additive lattice.

## The other pieces

- N(sqrt d): the norm of sqrt d. For x = a + b*sqrt d, N(x) = a^2 - d*b^2, so N(sqrt d) = -d.
- lambda(sqrt d): I have not pinned down a definition for this in my own notes. Before anyone tests the relation, this symbol needs an exact definition with its source.

## What a full table would need before the relation can be tested

1. The exact definition of lambda(sqrt d), with a reference.
2. A stated range of d (for example, all squarefree d up to some bound), so the sample is clear.
3. For each d: the fundamental unit eps (exact, as a/b + c/d*sqrt d form), and R_K = log|eps| computed to a stated precision.
4. The value of the right-hand side for each d, computed by the same definitions and with the same precision.
5. A stated tolerance for "match", chosen before looking at the results, plus an error bound from the precision used.
6. Cases where the fundamental unit is very large (the regulator grows fast), flagged separately, since float precision fails there.
7. Independent recomputation of a few rows by a second method.

Without items 1 and 5, a table cannot show agreement or disagreement, so the relation cannot be tested from it.

## Open questions for me

- Where does lambda(sqrt d) come from in the literature I am thinking of?
- Does the relation hold for all squarefree d, or only under extra conditions?
