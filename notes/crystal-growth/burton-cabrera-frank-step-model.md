# Burton-Cabrera-Frank (1951) step model: notebook page

Status: from memory, not yet checked against the printed paper. Anything marked OPEN is a gap I have not closed.

Source to read: W. K. Burton, N. Cabrera, F. C. Frank, "The growth of crystals and the equilibrium structure of their surfaces," Phil. Trans. R. Soc. A 243 (1951), 299-358.

## Setup (from memory)

- A vicinal surface is a train of monatomic steps separated by terraces of width y.
- Adatoms diffuse on terraces with diffusivity D and desorb after a mean lifetime tau_s.
- Their combination gives a diffusion (kinetic) length lambda = sqrt(D tau_s).
- Steps absorb adatoms; a step's pull on the surface sets its effective chemical potential.

## Tanh-form step spacing (from memory, unverified)

The form I recall for the terrace-averaged growth rate of a step train with spacing y is of the type

  v(y) proportional to sigma * tanh(y / (2 lambda))

where sigma is the supersaturation. Limits I expect and want to check:
- y much smaller than lambda: tanh is near linear in y, so the train acts like a sum of nearly independent adatom sinks.
- y much larger than lambda: tanh goes to 1, so each step grows as if isolated.

OPEN: the exact argument of tanh (factor of 2, whether it is y/2 lambda or y/lambda), the prefactor, and whether the expression is for growth rate or for an equilibrium spacing. I have not derived this and will not trust it until I do.

OPEN: the step-spacing equilibrium result (the spacing that balances step-step repulsion against the supersaturation or curvature term). My memory has the functional form but not the constants.

## Departures I expect (marked as gaps)

- Protein crystals: steps may be pinned or kinked by impurity and macromolecular adsorption, and the adatom picture (single species, simple desorption) may not hold. OPEN: how the model changes when the growth unit is a large molecule with its own orientation and conformation.
- Organic crystals: anisotropic diffusion, strong step-edge energy anisotropy, and solvent-mediated attachment. OPEN: whether the isotropic D and single tau_s assumptions survive, and what replaces them.

Both departures are open until I read the derivation and find where the assumptions enter.

## Next steps for this page

1. Read the printed derivation of the terrace concentration profile between steps.
2. Re-derive the tanh form from the diffusion equation with absorbing steps, and check the factor in the argument.
3. Replace the OPEN lines with what the paper says, or with the specific assumption that fails for protein and organic cases.
