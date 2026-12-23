# Burton-Cabrera-Frank step model: spiral spacing vs. supersaturation

A notebook sketch, written from memory. Nothing here is checked against a source yet.
Items marked **[VERIFY]** are numbers or factors I would need from a full source before trusting them.

## Setup

A screw dislocation with Burgers vector b ends on the crystal surface. Each atomic layer that is added wraps around the dislocation, so the surface grows as a spiral of steps instead of needing 2D nucleation. Growth comes from a dilute supersaturation sigma in the vapor or solution.

Useful dimensionless drive: sigma = ln(c / c_e) (or Delta mu / kT at low sigma), where c is the actual concentration and c_e the equilibrium one.

## Sketch of the scaling

1. **Gibbs-Thomson limit on a step.** A step of curvature radius r is in equilibrium with the solution only at a critical radius. Balancing the step line energy against the chemical drive gives

   r_c ~ Gamma * Omega / (kT * sigma)

   where Gamma is the step free energy per unit length and Omega the area per growth unit. So r_c scales as 1/sigma: higher supersaturation, tighter curvature. **Scaling is solid; the prefactor (2 or other) is [VERIFY].**

2. **Spiral spacing.** For a spiral that is stationary in shape, the spacing between successive turns is set by the same balance, so

   lambda ~ C * r_c ~ C * Gamma * Omega / (kT * sigma)

   where C is a geometric factor of order a few times 2*pi. I remember the form lambda ∝ 1/sigma. **The constant C and whether lambda is measured at the center or far out in the spiral are [VERIFY].**

3. **Growth rate.** In the BCF picture the normal growth rate of the spiral is roughly proportional to sigma^2 at low sigma (the step-velocity and terrace-diffusion limits combine to give this). Combined with step spacing lambda, the rate of layer advance is v ~ (sigma^2) times a term depending on lambda. **The exact exponent and its crossover to sigma^1 at higher sigma are [VERIFY].**

4. **Limits.** The 1/sigma law should break down when lambda approaches the surface diffusion length (the steps then interact and the simple spiral picture fails) and at high supersaturation where 2D nucleation takes over. **Both thresholds are [VERIFY].**

## Numbers I would need from a full source

- The exact prefactor relating lambda to Gamma*Omega/(kT*sigma), including the geometric factor C. [VERIFY]
- Step free energy Gamma and its temperature dependence for the material of interest. [VERIFY]
- Surface diffusion length on terraces, which sets the validity window for the spiral picture. [VERIFY]
- Whether the source uses sigma = ln(c/c_e) or a linear form, since that changes the low-sigma constant. [VERIFY]
- Exponent of the growth rate in sigma and the crossover range. [VERIFY]

## Open questions for me

- Does the spacing measured on a real spiral (for example in AFM images of a growing crystal face) match 1/sigma over a usable range, or does it flatten?
- What is the cleanest way to check the factor of 2 versus 4*pi in r_c against a textbook derivation?

Status: sketch only. Trust the scaling form; do not trust any coefficient above until it is checked against Burton, Cabrera and Frank (1951) or a modern review.
