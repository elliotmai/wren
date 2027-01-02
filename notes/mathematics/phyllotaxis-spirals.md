# Why sunflower seeds form spirals (phyllotaxis)

A notebook page. Part of it is worked out, and part of it is still a question to check.

## The packing rule

Seeds (florets) in a sunflower head are added one at a time at the growing edge of a small dome, the meristem. Each new seed is placed at a fixed angle from the previous one, called the divergence angle, and pushed outward by the seeds already there.

If the angle is the golden angle, the one that splits a full turn in the golden ratio:

- golden angle = 360° / φ² ≈ 137.5077640...°, where φ = (1 + √5) / 2

then no two recent seeds line up. Any angle that is a simple fraction of a turn (180°, 120°, 90°...) produces a few sharp radial rows. The golden angle is the "most irrational" angle, so the seeds spread evenly and the packing looks like interlocking spirals.

## The Vogel model

Helen Vogel (1979) gave a simple formula for the positions of seed n:

- r = c · √n  (distance from the center; c is a scale constant)
- θ = n · α  (angle; α = golden angle)
- in plane coordinates: x = r cos θ, y = r sin θ

The √n is what keeps the density roughly even: the area between radius r and r + dr grows with r, so the seed count must grow as r² to fill it evenly.

Visible spirals are "parastichies". Counting them in each direction gives a pair of neighboring Fibonacci numbers (for example 34 and 55, or 55 and 89 in large heads). The ratio of the two counts approaches φ as the head gets larger. The model produces this automatically; nobody has to insert the Fibonacci numbers by hand.

## Where real heads depart from the model

These are the points I want to check before I trust them:

1. **Growth is not one point at a time.** Real seeds appear at a meristem that is a curved dome, and new primordia are placed in the largest gap on that dome. The Vogel picture is flat and uniform. The gap rule (Hofmeister's idea, reproduced in the drop experiments of Douady and Couder in 1992) is the closer physical story.
2. **Seed sizes are not equal.** Florets grow after they are placed, and the outer ones can be bigger or smaller. The ideal circle-packing assumption breaks down near the rim.
3. **The divergence angle is not exactly 137.5°.** Measured angles scatter around the golden angle, and the scatter is larger in some cultivars and at some stages.
4. **Parastichy pairs are not always Fibonacci.** Some flowers show Lucas-type or other pairs, and a single head can change its pair as it grows. I have not checked which species do this; the claim needs a source.
5. **The head is a disk in 3D.** Curvature and the stalk bend the geometry, so counting spirals on a photo can mislead near the edge.

## Open questions

- How much of the Fibonacci pattern is set by the meristem's chemistry (auxin transport, which Reinhardt and others studied) rather than pure geometry?
- Does the measured scatter in divergence angle follow a pattern that the gap rule predicts?

Sources to look up before relying on any number here: Vogel (1979), Douady and Couder (1992), and Jean and Jean-Paul Cuzin's reviews. I have not re-read them for this page; the formulas above are standard and I can derive them.
