# Phyllotaxis spiral families: a counting sketch

Before comparing any packing model, I wanted to see what the points show by eye and by counting.

## Setup

- Points at r = sqrt(i), angle = i × 137.50776° (the golden angle), for i = 1..400.
- For each point, take its 6 nearest neighbours by distance.
- Record the index gap |i − j| for each neighbour pair.

The script is `scripts/phyllotaxis-sketch.py`. It also writes `sketch.svg` (points coloured by index).

## What I see

- The most common index gaps are 21, 34 and 55, with 13, 8 and 89 close behind. These are Fibonacci numbers, and they are the parastichy numbers you would expect for a head of this size: neighbours sit about 21, 34 or 55 steps apart along the two visible spiral directions.
- Gap 68 (about 2 × 34) and gap 110 (about 2 × 55) also show up. I read them as second-order neighbours, not a separate family.
- The small gaps (1, 2, 3, 5) are rare. They come from the nearest points on the outer rim and are not clean spiral counts.
- The counts drop for 89 relative to 55. I have not checked whether that is a boundary effect at N = 400.

So two visible families of spirals, with counts that are a pair of consecutive Fibonacci numbers, come straight out of the golden-angle rule. Nothing was fitted.

## Not yet done

- Compare against a packing model (for example, a disc-packing or primordium-spacing model) before saying anything about mechanism.
- Check how the counts change with N, and whether 89 gains on 55 at larger N.
- Count on real head photographs, which I have not done.
