# Sunflower packing: golden angle vs. Vogel's disc (a sketch)

Status: written from memory, with no data. I have not measured any head, and the numbers below are recalled, not checked against a source.

## The two stories

**Golden-angle rule.** Each new floret (or primordium) is placed about 137.508 degrees (the golden angle, 360 / phi^2) from the last one. Because that angle is the most irrational one, no floret lines up with its predecessors for long, so the packing spreads out evenly. The visible spirals (parastichies) then fall on consecutive Fibonacci numbers, such as 34 and 55, or 55 and 89, depending on head size.

**Vogel's model (1979).** Place floret n at radius r = c * sqrt(n) and angle theta = n * 137.508 degrees. Equal increments in n give equal areas in the disc, so the density is uniform from center to edge. The spiral counts come out the same as the golden-angle rule, because the placement uses the same angle.

## Why they blur together in most heads

The two are not rivals. Vogel's formula is the golden-angle rule plus one extra choice: the radius grows as the square root of the index. That choice is what makes the packing uniform. When people say "the golden angle makes Fibonacci spirals," they are usually describing the angle, and the disc picture is the extra part that most accounts leave out. With a smooth model, the two give nearly identical spiral counts, so a head that looks right does not tell you which one made it.

## What would separate them

A measured head would need, at minimum:

1. A count of florets N for the whole head, and the (x, y) center of every floret from a photo or scan with a known scale.
2. The parastichy numbers counted directly on the head, not inferred from N, so the Fibonacci pair can be checked against the model.
3. A free fit of the divergence angle per head. The golden-angle rule predicts a fixed 137.508 degrees regardless of head size. Vogel's model also uses that angle, so the angle alone will not separate them. Only a large free-fit deviation would count against either.
4. The radial law. Vogel's model predicts r proportional to sqrt(n) and constant area per floret, which means density does not drop toward the edge. A growth model that adds florets ring by ring with a fixed timing (the Douady-Couder idea, from memory) predicts that the size of new florets changes as the head grows. So measuring floret size against index is the discriminating test, not the spiral count.

Prediction to check: if floret area is flat in n, the uniform-disc picture fits better. If area varies systematically with n, a growth-time model fits better.

## Open questions for me

- How big does a head need to be before the spiral counts can distinguish the two? My guess, unchecked, is that small heads cannot.
- Do real heads drift off 137.508 by a measurable amount, and does the drift track head size?
