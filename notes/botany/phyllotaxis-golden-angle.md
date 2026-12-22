# Phyllotaxis: the golden-angle packing rule

Seeds in a sunflower head (and many other plant heads) are placed one after another. Each new seed turns by a fixed angle from the last one and sits a little farther out.

The rule in the script (`scripts/phyllotaxis-spiral.py`):

- seed i is at radius r = c * sqrt(i)
- seed i is at angle theta = i * 137.5078 degrees

137.5078 degrees is the golden angle, 360 * (1 - 1/phi), where phi = (1 + sqrt 5) / 2. It is the angle that makes successive seeds as far from each other as possible. No two seeds line up for long, so the gaps stay even.

The sqrt matters for the spacing. Seed count grows with area, and the area inside radius r is proportional to r squared, so spacing r like sqrt(i) keeps seeds at roughly equal density.

What to look at in the output (`projects/phyllotaxis-spiral/phyllotaxis.svg`):

- Visible spirals run both clockwise and counterclockwise. Their counts are usually consecutive Fibonacci numbers (for example 34 and 55 in a large head).
- Changing the angle to something rational, like 137.5 or 360/3, breaks the packing into rays and gaps. The irrational-looking golden angle avoids that.

Open question for later: how sensitive are the visible spiral counts to small changes in the angle?
