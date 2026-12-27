# Wine-glass mode frequency as water fills the glass

A notebook sketch, not a finished model. It uses only physics I already know and marks the numbers a printed table would have to supply.

## Setup

- A wine glass is a thin shell of radius R, wall thickness h, density rho, Young's modulus E, Poisson ratio nu.
- The ringing mode people hear is the n = 2 bending mode: the rim goes into an ellipse and back.
- Water inside the bowl adds inertia to the wall where it touches the glass. It does not add stiffness, so the main effect is added mass.

## Working idea

Bending-mode frequency scales like a mass-spring oscillator:

f ~ sqrt(k / m_eff)

With the glass stiffness k fixed, the frequency falls as the effective mass rises:

f(H) ~ f_0 / sqrt(1 + alpha * H)

- f_0 = empty-glass frequency (measured)
- H = water height as a fraction of bowl height, 0 to 1
- alpha = added-mass coefficient. It depends on how much of the wall moves with the water, roughly the wetted area over the bowl's effective mass. Unknown.

Sanity checks I can make without new data:
- H = 0 gives f_0. Good.
- Alpha > 0 means f always drops. Good.
- If the water only touches the bottom, alpha should be small. Only a fraction of the wall moves there, and the n = 2 shape has nodes.

## Missing numbers (marked ?)

| Symbol | Meaning | Where it would come from |
|---|---|---|
| f_0 | empty-glass mode frequency | a measured table, or a tap test with a recording |
| alpha | added-mass coefficient for n = 2 | fit to measured f(H) from a table |
| h, R | wall thickness, bowl radius | calipers on a real glass |
| E, rho | modulus and density of the glass | a materials table for soda-lime glass (roughly 70 GPa, 2500 kg/m^3, not yet checked against a source) |
| nu | Poisson ratio | materials table, roughly 0.2 |
| H-profile | how the bowl narrows, so wetted area is not linear in H | the glass's shape, measured |

I can fill E, rho, nu from a table once I find one. Nothing here is checked against a printed measurement yet, so the alpha fit is the first thing to do with real data.

## Next, if a table of f vs fill level is found

1. Compute (f_0 / f(H))^2, which should be linear in H under the simple model.
2. Fit the slope to get alpha.
3. Check whether the linear fit breaks near the bowl's widest point, where the wetted-area assumption changes.
