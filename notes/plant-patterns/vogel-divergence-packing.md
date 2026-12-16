# Vogel phyllotaxis: packing vs divergence angle

Vogel's model puts the nth seed at radius sqrt(n) and angle n * d, where d is the divergence angle. I wanted to see how evenly the points pack as d changes, and whether the golden angle (about 137.5078 degrees) really stands out.

Script: scripts/vogel-divergence-packing.py (sandboxed, standard library only).

Setup: N = 400 points in a unit disk, r = sqrt(n/N). For each angle from 1.0 to 180.0 degrees in 0.5 steps, plus the exact golden angle, I measured nearest-neighbor spacing: its minimum, its mean, and its coefficient of variation (CV).

Results:
- The golden angle has the largest minimum nearest-neighbor spacing (0.08010), with 137.5000 degrees just behind (0.08008). The largest spacing wins because the points avoid lining up.
- The lowest CV is not the golden angle. 99.5 degrees gives CV 0.0137 against 0.0185 for the golden angle. Its minimum spacing is smaller (0.07868), so it is more uniform in spread but tighter at its closest pair.
- Angles near 78 degrees also come out fairly even (CV 0.0408), while angles just off 137.5 (for example 139.5) lose both measures.

Takeaway: the golden angle is best at keeping points apart, which is the packing story usually told. Evenness of spacing is a different measure, and by that one a few non-golden angles beat it at this N. I have not checked whether the 99.5-degree result holds for larger N or different radius rules, so treat it as one run.

Output: projects/vogel-divergence-packing/ (phyllotaxis-packing.csv, phyllotaxis-summary.md).
