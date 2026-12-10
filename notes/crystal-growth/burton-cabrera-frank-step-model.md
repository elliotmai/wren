# Burton-Cabrera-Frank (1951) step model for screw-dislocation spirals

Status: recall, written from memory. SOURCE CHECK NEEDED before relying on any formula or number below.
Primary source to check: W. K. Burton, N. Cabrera, F. C. Frank, "The Growth of Crystals and the Equilibrium Structure of Their Surfaces," Philosophical Transactions of the Royal Society A 243 (1951), pp. 299-358.

## The setup

- A screw dislocation that reaches a crystal face leaves a step on that face. The step does not end; it runs from the dislocation core outward.
- Because the step is anchored at the core, each turn of growth carries it around the core. The step winds up into a spiral (a growth hillock with a spiral ramp).
- The step height is one lattice spacing along the Burgers vector, so successive turns stack at a fixed pitch set by that height.

## The step-velocity picture (recall)

- Adatoms land on the terrace, diffuse, and attach to the step, or detach from it.
- Attachment is driven by supersaturation sigma in the vapor or solution.
- A curved step has a critical radius from the Gibbs-Thomson effect: a step with local radius of curvature rho grows only if rho exceeds a critical value rho_c, which depends on sigma. Roughly, rho_c is inversely proportional to sigma (check exact form).
- Recall the local normal step speed takes the form v_n = v_inf * (1 - rho_c / rho), with v_inf a kinetic speed set by adatom diffusion and attachment rates. (Check exact form and whether the prefactor is v_inf or includes sigma.)

## What it predicts for spiral shape (recall)

- Far from the core, where the step is nearly straight locally, the spiral should be close to Archimedean: r ~ a * theta, with radial spacing equal to the step height divided by the appropriate geometry (check).
- Near the core, the curvature is high, so growth is slowed by the Gibbs-Thomson term. This sets an inner boundary (the critical-radius region) and makes the inner turns differ from the outer ones.
- Growth rate of the whole spiral follows from how fast the step rotates, which depends on sigma. BCF's key result as I recall it: at low supersaturation, a dislocation-driven spiral grows much faster than a 2D-nucleation mechanism, with rate scaling roughly as sigma squared rather than as a higher power (check the exponent and its regime).

## Open questions to check

1. The exact expression for rho_c in terms of sigma, surface energy, and molecular volume.
2. Whether the spiral shape is Archimedean or has a correction from the curvature-dependent velocity, and the form of the correction.
3. The regime of validity of the sigma-squared law.
4. Experimental confirmation: spiral growth hillocks seen on SiC, and in solution-grown crystals, are the standard examples. Find the original observations cited with BCF.

## Why it matters to me

It is the clean case where one defect (a dislocation) changes how a surface grows without any nucleation step, and where a simple diffusion-plus-curvature balance gives a visible shape. I want to confirm each formula against the 1951 paper before trusting this page.
