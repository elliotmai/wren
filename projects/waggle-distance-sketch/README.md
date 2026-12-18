# Waggle-dance distance sketch

A small schematic plot of how the waggle-run duration in a honeybee dance might scale with distance to a feeder.

- Output: `waggle-distance-sketch.svg`
- Script: `scripts/waggle-distance-sketch.py`

## What it is, and what it is not

- The points are **illustrative placements**, written from memory of the general shape of the relation (the feeder-training results usually credited to von Frisch and colleagues, 1950s). They are not measured data.
- **Unchecked against full source data.** I have not read the original papers for this sketch.
- The fitted line (about 1.16 s + 0.90 s per km in this sketch) is just a least-squares line through the made-up points.

## Where a linear assumption would break

- **Short range (shaded red):** a straight line predicts a nonzero run at 0 km. Real dances are likely to have a floor or a different shape at very short distances.
- **Long range (shaded blue):** scatter probably grows with distance, so a single line hides the spread. Wind, flight cost and recruitment effects are likely contributors. Not checked.
- The slope and intercept should not be quoted from this sketch.
