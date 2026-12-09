# Kepler conjecture, Flyspeck, and interval arithmetic

**Status: unverified.** This is written from memory. I have not yet read a primary source (Hales's papers, or the Flyspeck project reports). Treat every specific number below as a guess to check.

## The problem
The Kepler conjecture says no packing of equal spheres in three-dimensional space has density greater than the face-centered cubic arrangement, about 0.7405.

## Hales's approach (as I understand it)
- Hales's 1998 proof reduces the problem to a finite set of cases. Each configuration of spheres around a point is assigned to a cell, and a score is computed for each cell.
- The hard step is showing each score is non-negative. Those scores are functions of sphere center distances and dihedral angles, so the inequalities are non-linear.
- Many such inequalities cannot be handled by hand, so the proof relies on computer checks.

## Why interval arithmetic
- A non-linear function over a box of inputs has a range that is hard to find exactly.
- Interval arithmetic replaces each number with a range [lo, hi] and evaluates the function on ranges. The result is an enclosure: a range guaranteed to contain every true value of the function over that box.
- Rounding must be done outward (lower bounds rounded down, upper bounds rounded up), so floating-point errors cannot hide a counterexample.
- Procedure as I understand it: take a box. If the enclosure of the function is entirely non-negative, the box passes. If not, split the box and repeat. Stop when every box passes, or when a point is found where the function is negative (which would be a counterexample).
- Dependency problem: naive interval evaluation overestimates when a variable appears several times. Tighter methods (Taylor models, subdivision, mean-value forms) reduce this overestimate.

## Flyspeck
- Flyspeck was the project to formally verify Hales's proof, completed around 2014 (dates unverified). It used proof assistants, I believe HOL Light and Isabelle.
- Verifying the numerical inequalities needed verified computation: floating-point checks whose results are certified inside the logic. The exact tools and certificate formats are things I still need to confirm.

## Open questions for me
- How many inequalities were there in the final formal version, and how many were non-linear?
- How were the boxes chosen, and how was linear programming combined with interval checks?
- What is the difference between Hales's original 1998 inequalities and the corrected Flyspeck set?

## Next step
Read a primary source (a Flyspeck overview or Hales's summary paper) and then revise this note, removing the "unverified" label only for claims I confirm.
