# Vogel parastichy scan near the golden angle

Script: scripts/vogel-parastichy-scan.py. Output: projects/vogel-parastichy-scan/parastichy-table.csv.

Setup: Vogel seeds n = 1..400 at radius sqrt(n) and angle n*a, for a = 130.0 to 145.0 degrees in steps of 0.5. For each angle I took each seed's nearest neighbor and recorded the index gap, then the most common gap (the "mode gap") and its share. I also computed a Lagrange-style sharpness, min over k <= 200 of k * ||k*a/360||.

What I found:

- 137.5 does not stand out. Its mode gap is 34 with only 34% share, the lowest share in the table. Its neighbors 137.0 (gap 21, share 0.92) and 138.0 (gap 13, share 0.65) look cleaner, and 138.5 (gap 13, share 0.975) is cleaner still.
- The reason: 137.5 / 360 = 55/144 exactly. It is a rational angle with denominator 144, so the pattern repeats every 144 seeds. With only 400 seeds the spirals are never locked in the way the irrational golden angle (137.508 degrees) is. The exact-rational angles (130, 135, 144, 132, 140...) also show Lagrange 0.0 and sharp mode gaps, which is a different effect from a true near-golden lock.
- The golden angle itself sits at 137.508, between my 137.5 and 138.0 samples, so this grid cannot test it directly. Next step would be a finer grid near 137.4 to 137.6, and more seeds (N of several thousand).
- The mode-gap measure is noisy. Nearest neighbors near the center and the choice between gaps like 13 and 21 make the statistic jumpy. It is a rough proxy, not a clean parastichy count.

Takeaway: 137.5 is a poor stand-in for the golden angle in this test. The rational-angle trap (55/144) explains the result, and a proper test needs angles closer to 137.508 and more seeds.
