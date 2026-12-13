# Phyllotaxis packing sketch (Vogel model)

Script: `scripts/phyllotaxis_packing_sketch.py` (standard library only).

## Setup
- Point k sits at radius c*sqrt(k) and angle k*g, with g the golden angle.
- g = 2*pi*(2 - phi), phi = (1 + sqrt 5)/2, so g = 137.5078 degrees (the 137.5 in the sketch is a rounding of this).

## My derivation
- A disk holding n points has area pi*c^2*n, so each point owns about pi*c^2.
- If the local packing were a perfect hexagonal lattice, each cell has area (sqrt 3 / 2)*d^2, giving d = c*sqrt(2*pi/sqrt 3) = 1.9046*c.

## Measured (nearest-neighbor distance, points with k in the outer three quarters)

| n    | mean nn | min nn | max nn | mean / prediction |
|------|---------|--------|--------|-------------------|
| 200  | 1.693   | 1.673  | 1.733  | 0.889 |
| 500  | 1.699   | 1.676  | 1.747  | 0.892 |
| 1000 | 1.711   | 1.676  | 1.774  | 0.898 |
| 2000 | 1.696   | 1.676  | 1.757  | 0.891 |

## What I think
- The mean spacing does not move with n, so the sketch has settled into a stable local pattern.
- The hexagonal estimate is about 11% too large. Density is fixed by the area argument, so the shortfall means the Vogel arrangement is not a uniform hex lattice locally. Its nearest neighbors sit in a tight band near 1.68 to 1.77 c.
- Open question: what exact local geometry gives the mean of about 1.70 c? I have not derived that yet.
