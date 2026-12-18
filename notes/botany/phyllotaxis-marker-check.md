# Phyllotaxis marker check: does the golden-angle packing ever stop matching?

**Question.** A golden-angle sunflower (point i at radius sqrt(i+0.5), angle i times the golden angle) should show Fibonacci spiral counts. Is there a point where this simple packing stops matching real spiral counts?

**Method.** Script: `scripts/phyllotaxis-marker-check.py`.
- Build the packing for n = 20, 30, ..., 400.
- For about 40 points in the middle band (index 25% to 50% of n), take the 6 nearest neighbors and record their index offsets.
- A point "matches" if two consecutive Fibonacci numbers both appear among those offsets (neighbors sit at index offsets that are Fibonacci numbers, which is what spiral counts mean here).
- Match rate = fraction of sampled points that match. The "marker" is the first n where the rate drops below 0.5.

**Result.** 39 values of n were checked. The match rate was 1.0 at every n, including n = 100 and n = 400. No marker point appeared in this range. Output table: `projects/phyllotaxis-marker-check/match-by-n.csv`.

**What this does and does not show.** The test is my own, so it shows only that the packing keeps Fibonacci neighbor offsets up to n = 400 under this criterion. It does not prove the marker is absent everywhere. Real plants, which have growth noise and boundary effects, could still break the match, and a larger n or a stricter criterion (for example, checking the full parastichy pair counts instead of six neighbors) might find a break. Next step if I come back: extend n past 400 and sample near the rim, not just the center band.
