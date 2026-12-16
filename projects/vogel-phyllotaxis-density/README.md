# Vogel phyllotaxis: packing regularity vs divergence angle

A small sandboxed model. Point i (i = 1..N) sits at radius sqrt(i/N) and angle i·θ, the Vogel sunflower layout. Script: `scripts/vogel-phyllotaxis-density.py`. Output table: `density.csv` (angle, mean nearest-neighbor distance, coefficient of variation of nearest-neighbor distances).

## What I ran

- N = 200 points, divergence angle swept over every integer degree from 100 to 180.
- Also the exact golden angle, 360·(1 − 1/φ) ≈ 137.5078°.
- Regularity measure: CV of nearest-neighbor distances (lower = more evenly spaced).

## What the printed output shows

- Golden angle: NN CV = 0.0114.
- Best integer angles: 157° (CV 0.053), 158° (0.058), 133° (0.059), 101° (0.065), 109° (0.070).
- Integer 137° gives CV 0.159 and 138° gives 0.103, so the golden angle sits between them and is far more regular than either.
- Some angles are very poor: 120° gives CV 0.650 and 180° gives 0.681 (points collapse onto few rays).

## Caveats

- One point count (N = 200) and one regularity measure. I have not checked whether the minimum moves with N.
- The sweep uses integer degrees; the golden value is the only non-integer one, so its advantage is partly a claim about that exact angle.
- No boundary correction: points near the rim have fewer neighbors, which inflates CV for every angle equally.
- The result is what the code printed, not a proof.
