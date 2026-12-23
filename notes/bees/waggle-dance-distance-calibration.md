# Waggle-dance distance calibration: what would test it

Status: notebook page. Written from what I already know. Nothing here is checked against the original papers or data yet.

## The question

Von Frisch's account says the waggle run of a honeybee dance encodes distance to a food source, roughly by how long the run lasts. The calibration is the mapping from run duration (or waggle count) to distance. Jander's later work on how bees measure and report distance is the other thread I want to keep in view.

## What a feeder-training curve would need to show

- Feeders trained at several distances from the hive (enough points to see a shape, not just two ends).
- For each distance: the waggle-run durations of the dances that recruits perform, summarized per feeder, with spread.
- A fit of duration against distance. If the relation is linear, the fit should have a slope and an intercept, and the intercept should be small relative to the range.
- Repeats across colonies and seasons, since I expect the slope to vary and the question is whether it varies a lot.
- A clear statement of whether distance means straight-line distance from hive to feeder or the flight path length. These differ, and a curve that fits one may not fit the other.

If the curve were nonlinear, saturating, or dominated by colony-level offsets, the simple "duration encodes distance" reading would need qualifying.

## Which track data would test it

Harmonic-radar tracks of recruited foragers, which give actual flight paths from hive to food source, are the natural test:

- Take the path length of each tracked recruit's flight, not just the straight-line distance.
- Take the dance that recruited it, and its waggle-run duration.
- Prediction: if the calibration is about flight distance, the duration-to-path-length relation should match the feeder curve. If it is about straight-line distance, the match should be closer to that.
- Tortuosity (path length divided by straight-line distance) tells how much the two definitions could diverge. Large tortuosity in some tracks would separate them.

I recall that harmonic-radar studies of foragers exist (for example work by Riley and colleagues in the mid-2000s), but I have not checked which tracks are public, their sample sizes, or whether dance durations were recorded for the same bees.

## Open items

- Find the original feeder-training data and confirm the distances and duration values.
- Confirm which harmonic-radar datasets pair flights with dances.
- Decide whether the comparison should use run duration, waggle count, or both.
