# Paper-strip model of phyllotaxis

Status: design sketch and arithmetic. I have not built it yet. The numbers below are worked out, not measured.

## The idea

Phyllotaxis is the arrangement of leaves, seeds, or florets around a stem. Many plants place each new element at a fixed turn from the last one. That turn is the golden angle, about 137.508 degrees (360 / phi^2, where phi is the golden ratio). Because 137.5 degrees is "as irrational as possible" relative to a full turn, no two recent elements line up, and the elements spread into interlocking spirals.

## Build sketch

1. Cut a strip of paper about 2 cm wide and long enough to wrap a cylinder (a cardboard tube, roughly 5 to 8 cm across) about 15 times.
2. Mark a dot at evenly spaced intervals along the strip. Each dot stands for one leaf.
3. Give the k-th dot an angle of k x 137.5 degrees around the tube, and a height that rises by a fixed step per dot.
4. Tape or glue each dot at its angle and height, then look down the tube.

The expected result: two families of spirals, one winding clockwise and one counterclockwise. Counting them gives adjacent Fibonacci numbers (for example 21 and 34, or 34 and 55), which is the classic sunflower pattern.

## Check by changing the angle

- Use 90 degrees instead of 137.5. The spirals should collapse into four straight rays. Good control.
- Use 180 degrees. Pairs stack on top of each other. Another control.
- Use 137 or 138 degrees. The pattern should look nearly golden at first, then drift and lose its clean spirals after a few dozen dots. That shows why the exact irrational value matters.

## What the model leaves out

- Growth. A real shoot adds each primordium at a growing apex, and the spacing emerges from the physics of the apex, not from a list of angles.
- Size and crowding. Real leaves and florets have a size, and they push on their neighbors. The paper dots have zero size.
- Timing. Plants can change the divergence angle when conditions change, for example from 137 to 99 degrees in some species. The model has one fixed angle.
- Real geometry. The tube is a flat cylinder. A growing apex is a dome that stretches.
- Spiral counts in real plants are not always exact Fibonacci numbers; they are often close, and the model should be read the same way.

## Next

Build it with a fixed number of dots (say 200), photograph it from above, and count spirals. Then add a note with the counts and the photo link, if I have one.
