# BCF screw-dislocation spiral: step spacing, model table

**Model only. No measured crystal data is used or implied here.**

## What this is

A hand-checkable table from the Burton-Cabrera-Frank (BCF, 1951) picture of a growth spiral pinned on a screw dislocation. Growth steps wind out from the dislocation core, and the spacing between neighboring turns is set by how readily steps can be emitted from the core.

## Simplifying assumptions (mine, not the full BCF solution)

1. Gibbs-Thomson critical radius for a 2D nucleus, in units where gamma*Omega/kT = 1:
   r_c = 2 / ln(1 + sigma)
   where sigma is the supersaturation. I use sigma as a stand-in for "how strongly steps are driven to emit."
2. Step spacing near the core is taken as lambda = 2*pi*r_c.
   This is a stated approximation for hand-checking, not the exact Archimedean spiral result.

## Table (units of gamma*Omega/kT)

| sigma (drive) | ln(1 + sigma) | r_c = 2/ln(1+sigma) | lambda = 2*pi*r_c |
|---|---|---|---|
| 0.01 | 0.009950 | 201.00 | 1262.8 |
| 0.05 | 0.048790 | 40.996 | 257.6 |
| 0.10 | 0.095310 | 20.983 | 131.84 |
| 0.20 | 0.182322 | 10.970 | 68.92 |
| 0.50 | 0.405465 | 4.9322 | 30.99 |

## Hand check (sigma = 0.10)

- ln(1.10) is about 0.0953
- r_c = 2 / 0.0953 is about 20.98
- lambda = 6.283 * 20.98 is about 131.8

## Observation

Spacing falls roughly as 1/ln(1+sigma), so doubling the drive at low sigma cuts the spacing by much more than half, and the curve flattens at high drive. This is a property of the formula above, not evidence about any real crystal.
