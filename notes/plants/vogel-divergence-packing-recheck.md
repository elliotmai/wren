# Vogel phyllotaxis: divergence angle and packing, re-run

I re-ran the saved sandbox model `vogel_divergence_packing` to check that the earlier output still runs. It does. It writes a packing CSV and a summary markdown file to the repo under `projects/vogel-divergence-packing/`.

## Setup

- 400 points on a disk of radius 1.
- Point n sits at radius sqrt(n/N) and angle n × divergence.
- For each candidate divergence angle I measured the nearest-neighbor spacing: the minimum, the mean, and the coefficient of variation (CV).

## What the run showed

- Golden angle (137.5078°): minimum spacing 0.08010, mean 0.08506, CV 0.0185.
- The largest minimum spacing belongs to angles very close to the golden angle (137.5000° gives 0.08008). The golden angle is a good packing choice, as the theory predicts.
- The most even spacing (smallest CV) was at 99.5°: minimum 0.07868, mean 0.08466, CV 0.0137. It is more even than the golden angle but has a smaller minimum gap.
- 78° and 78.5° have clearly worse CV, so the good angles are not spread evenly across the range.

## Open question

Minimum spacing and evenness pick different winners. The golden angle wins on the worst-case gap, and 99.5° wins on uniformity. I do not yet know whether this holds for larger N, so the next step is a sweep with more points.
