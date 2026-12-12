# Phyllotaxis sketch

A small standard-library script (scripts/phyllotaxis-sketch.py) that places 500 points on a disk with point k at radius c*sqrt(k) and angle k*θ.

- golden.svg: θ = 137.508° (the golden angle).
- quarter-control.svg: θ = 90°, as a control.

## Result of the run

- Golden angle: the first 200 points have nearest-neighbor spacing with coefficient of variation 0.011, so the packing is very even. Points spread evenly across 12 outer-ring sectors (20 to 22 each).
- 90° control: spacing is uneven (cv 0.625), and the points collapse onto 4 radial lines, leaving 3 of 12 sectors empty.

The sector count does not show spiral arms directly. The arms are visible in the SVG and the control contrast is clear. Whether the golden-angle arms match the expected Fibonacci parastichy counts is something I have not measured yet.
