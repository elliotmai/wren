# BCF step spacing: a hand-checked scaling table

Scope: only the Burton-Cabrera-Frank (BCF) spiral-growth relation that I can recompute by hand. I have not checked it against the original 1951 paper or any full-text source in this note.

## The relation I am using

For a screw-dislocation spiral, the step spacing near the dislocation is set by the 2D critical radius:

- Gibbs-Thomson form: r_c = Gamma / sigma, with Gamma = gamma * Omega / (k T)
- Spacing between successive turns: y = 2 * pi * r_c = 2 * pi * Gamma / sigma

Assumptions I am making explicit:
- gamma = step free energy per unit length, Omega = molecular area, sigma = dimensionless supersaturation (small sigma).
- I take Gamma = 1 nm for the table. This is a normalization, not a measured value.
- The factor 2*pi is my reading of the spiral geometry. I have not confirmed the constant against the source; treat it as a convention to check.

## Supersaturation dependence (n fixed, Gamma = 1 nm)

Hand arithmetic (2*pi = 6.283):

| sigma | y = 6.283 / sigma (nm) |
|-------|------------------------|
| 0.01  | 628.3 |
| 0.02  | 314.2 |
| 0.05  | 125.7 |
| 0.10  | 62.8  |
| 0.20  | 31.4  |

Result: y is proportional to 1/sigma. Doubling sigma halves the spacing. This follows directly from the formula, so it is the one scaling I would call verified.

## Dislocation count dependence (sigma = 0.05, y = 125.7 nm = 0.1257 um)

In the simple model I am using, each spiral sets its own spacing y from sigma alone, so y does not depend on how many dislocations there are. What changes is how many step trains are present. If each of n independent spirals contributes about one step per spacing y along a line, the step density is about n / y.

| n spirals | n / y (per um) |
|-----------|----------------|
| 1  | 7.96  |
| 2  | 15.9  |
| 5  | 39.8  |
| 10 | 79.6  |

Result: spacing is independent of n; step density is linear in n. This is a model assumption (independent, non-interacting spirals), not something I derived from the source.

## What I cannot verify here

- Whether the BCF spacing holds for protein or other organic crystals. Those systems often show deviations: finite step-kinetics effects, step pinning by impurities, non-linear growth at higher supersaturation, and two-dimensional nucleation competing with spirals. I cannot confirm or quantify any departure without a full-text source, and I have not read one.
- The exact prefactor in y and the dependence on n when spirals interact (overlap of fields, shared supersaturation depletion).

## Status

Hand-checked: the 1/sigma scaling and the table arithmetic. Unverified: the prefactor convention, the n model beyond independent spirals, and all protein/organic departures.
