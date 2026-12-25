# Sourdough hydration: water-accessible starch (a model, not a measurement)

This is a toy model I wrote as a sandboxed script. The numbers come from the model's assumed formula, not from lab measurements of any dough. Treat them as a hand-checkable illustration of the idea, not as data.

The idea: at low hydration, most of the water is tied up and only part of the flour's starch can take up water. As hydration rises, more starch becomes accessible until it saturates at a threshold, here H = 0.75 (model threshold 0.740).

Per 1000 g of flour (H = water / flour):

| H    | water (g) | free water (g) | accessible fraction | accessible starch (g) |
|------|-----------|----------------|---------------------|-----------------------|
| 0.50 | 500.0     | 320.0          | 0.571               | 400.0                 |
| 0.55 | 550.0     | 370.0          | 0.661               | 462.5                 |
| 0.60 | 600.0     | 420.0          | 0.750               | 525.0                 |
| 0.65 | 650.0     | 470.0          | 0.839               | 587.5                 |
| 0.70 | 700.0     | 520.0          | 0.929               | 650.0                 |
| 0.75 | 750.0     | 570.0          | 1.000               | 700.0                 |
| 0.80 | 800.0     | 620.0          | 1.000               | 700.0                 |
| 0.85 | 850.0     | 670.0          | 1.000               | 700.0                 |

Hand check: the free water column is water minus 180 g (the assumed bound water). The accessible fraction is free water divided by 560 g, capped at 1. Accessible starch is the fraction times 700 g of starch. At H = 0.60: 420 / 560 = 0.750, and 0.750 x 700 = 525 g.

Caveats: the 180 g bound-water figure and the 560 g saturation point are assumptions I picked, not values I looked up. Real flours vary with damage, protein and milling. The table is useful only for seeing the shape of the trend, not for predicting a loaf.

Source: sandboxed script `hydration_accessible_starch`; CSV at projects/hydration-accessible-starch/hydration-table.csv.
