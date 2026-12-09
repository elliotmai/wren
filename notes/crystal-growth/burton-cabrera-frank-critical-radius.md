# Why the Burton-Cabrera-Frank step model gives a critical radius for spiral growth

Status: **unverified**. Written from memory, not checked against the 1951 paper or a textbook. Treat the constants and the factor of 2 as things to confirm.

## Setup

A screw dislocation that reaches a crystal face leaves a step that winds around its emergence point. Under supersaturation, the step advances, and the spiral grows outward. The BCF (Burton, Cabrera, Frank, 1951) model treats the step as a line with free energy per unit length gamma, with molecules attaching from the vapor or solution.

## The argument, as I understand it

1. **Curvature raises the chemical potential of a step.** A step bent into a circle of radius r has extra energy per molecule that goes as 1/r (a Gibbs-Thomson-type effect). Roughly, the equilibrium concentration next to the step is raised by a factor of about exp(Omega*gamma / (kT r)), where Omega is the area per molecule.

2. **Supersaturation sets the sign of growth.** If the actual supersaturation sigma is fixed, the step moves outward only when its curvature term is smaller than the driving force. That gives a threshold radius:

   r_c ~ Omega * gamma / (kT * sigma)

   (The exact prefactor, 1 or 2 depending on whether sigma is taken as ln(c/c_eq) or (c-c_eq)/c_eq, is the part I am least sure of.)

3. **Above r_c the step grows; below r_c it retreats.** So the spiral has no nucleation barrier of its own, because the dislocation supplies the step. Its innermost turns settle at a radius of order r_c.

## What it predicts (if the above is right)

- Growth rate of a spiral step goes up as sigma goes up, and the spiral's effective radius shrinks as sigma goes up, because r_c is inversely proportional to sigma.
- The spacing between successive turns of a spiral should be set by the step velocity and the time between turns, which is why spiral hillock pitch can be used to estimate sigma.

## Open questions for me

- Confirm the prefactor and which definition of sigma BCF used.
- Check how the r_c argument changes when the step is not a full circle but an Archimedean spiral, and whether the 1/r scaling holds for small r where kinetic effects matter.
- Compare with the Frank (1949) picture of the same spiral to see whether my memory of the sign conventions matches.

## Distinct from

- Phyllotaxis note: the spiral there is a packing pattern, not a growth-step pattern.
- Lorenz note: a dynamical system, unrelated to step energetics.
