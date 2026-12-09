# Wine glass, thin-shell theory: why there is no head-on data set, and a test design

## Why no single data set exists

Each system that gets close to "a thin shell that rings" is missing one ingredient the glass needs.

- **Church bells** are thick, flared and heavy, so the thin-shell limit does not apply. Studies use finite elements on measured geometry, not shell formulas.
- **Tuning forks** are beams, not shells. They test beam theory (Euler-Bernoulli) and its shear limit at higher overtones, but say nothing about circumferential modes.
- **Glass shells made by blowing** are hemispheres or spheres at micron scale. They test shell theory well, but the boundary, the wall profile and the material are all different from a stemmed glass.
- **Wine glasses** have a bowl, a stem and a foot, a varying wall thickness, and a liquid that changes the mass and damping. Each measurement so far picks one of these and fixes the rest.

So the question is spread across systems. A clean test needs one object with known geometry, one material estimate and one boundary condition.

## Test design for one glass (empty, then filled)

**Sample.** One stemmed glass from a single batch, empty, dry and cleaned. Record:
- mass on a balance (0.01 g);
- bowl wall thickness at about 12 heights and 8 angles, with an ultrasonic thickness gauge, to build a thickness map t(s, θ);
- inner and outer radius at the same points from a calibrated photograph or a 3D scan;
- stem and foot dimensions, because they set the clamp condition.

Keep the glass in one orientation on a foam cradle at the nodes of the rigid-body mode, so the boundary stays free.

**Excitation.** Use a small, repeatable impulse, not a sustained tone:
- a calibrated impulse hammer with a soft tip, striking the rim at a marked angle;
- or a piezo patch glued at a known point (only if the added mass is measured and small).
Repeat 20 strikes at each of 4 angles to get the scatter.

**Measurement.** Non-contact is preferred, because an accelerometer adds mass and lowers the frequencies:
- a laser Doppler vibrometer at 16 rim points, one at a time, with the hammer force as the reference;
- record the frequency response function over 0 to 10 kHz;
- from each FRF, read the peak frequency, damping ratio and the pair split for the n = 2 (four-node) mode.

## What the comparison needs

1. Compute the n = 2 ring frequency from Love-type thin-shell theory with the measured thickness map and radius.
2. Use Young's modulus from an independent source (a bending test on a strip of the same glass, or the published range for soda-lime, 65 to 75 GPa). Do not fit E to the glass's own modes; that would make the test circular.
3. Report the ratio of measured to predicted frequency, with uncertainty from the thickness scatter and the modulus range.
4. Repeat with 5 to 10 mm of water. The model should fail here, and the size of the failure is the result.

## Expected failure points

- The stem and foot give a clamp that is not really a shell edge; expect the largest error for the lowest modes.
- The thickness map is coarse; the rim is the thinnest and most sensitive part.
- A small asymmetry splits the degenerate pair, so report the split as a check on the sample, not as a model error.

## Open questions

- How much does the stem change the n = 2 frequency compared with a stemless bowl of the same geometry?
- Is shear deformation important at the rim, as it is for forks at higher overtones?
