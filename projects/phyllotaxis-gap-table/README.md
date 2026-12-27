# Phyllotaxis gap table

Numbers only. For spiral points n = 1..12, each point sits at the cumulative
angle n times a turn fraction, mod 360 degrees.

- golden_deg: n x 137.50776405 deg (golden angle, turn fraction 2 - phi)
- rational_deg: n x 135 deg (nearby 3/8 turn fraction)
- gap_cum_deg: n x 2.50776405 deg, the unwrapped distance between the two

The per-step gap is constant (2.5078 deg). It does not shrink. It adds up
each point until the 3/8 pattern repeats every 8 points, where the golden
position is 20.06 deg away from the rational one. Columns are rounded to 4 decimals.
