# Vogel parastichy check

A small standard-library script (`scripts/vogel-parastichy.py`) that places sunflower seeds with the Vogel model (seed k at radius sqrt(k), angle k times the angle) and counts how often each seed's six nearest neighbors sit at Fibonacci index offsets.

## Result (one run)

- At the exact golden angle, every interior neighbor offset is Fibonacci (fib_share 1.000) for n = 300, 600, 900, and the top offsets are the expected pairs (13/21, 21/34, 34/21).
- Detuning the angle by 0.01% changes nothing at these sizes.
- At 0.1% detuning the share falls to 0.72 to 0.92 for larger n, so the spiral starts to break there.
- At 1% and 5% detuning the lattice is gone (share about 0.33, offsets like 13/26 and 5/10).

## Caveats

- Neighbor search uses a window of plus or minus 150 indices, so it only sees local contacts.
- Only seeds between 10% and 60% of the outer radius are counted, to keep the crowded center and the rim out.
- The Fibonacci share is a simple proxy for the parastichy count, not a full lattice fit.

Output: `vogel-parastichy.csv`.
