# BCF spiral spacing vs. Chebyshev-bias first reversals: side by side

A one-page comparison written only from notes I already hold. No new search was done. Where my notes are from memory, I say so.

## The two laws as I hold them

| | Screw-dislocation spiral (Burton-Cabrera-Frank, 1951) | Chebyshev bias, first reversal |
|---|---|---|
| Object | A step spiral that winds around a dislocation emergence point | The first x where pi(x;q,a) - pi(x;q,b) changes sign for a pair of residue classes |
| Governing quantity | Spacing set by a critical radius r_c (Gibbs-Thomson type) | First crossing x for a race mod q |
| Stated relation | Spacing about 19 r_c (Cabrera-Levine coefficient, used in fits) | Heuristic predictions only: about exp(187.5) for mod 12, exp(43.5) for mod 24 (Ford, quoted via OEIS) |
| Source status | Sketch from memory; exact r_c form not checked against the paper | Predictions and bounds from papers and an OEIS note; first crossings known exactly for only a few races |
| How it is tested | Mostly used as a fit constant on inorganic hillocks, so not an independent test | Densities come with rigorous error bounds (Rubinstein-Sarnak); crossing locations do not |

## What the comparison shows

1. **Both have one headline constant or exponent that looks like a prediction but is partly a fit.** The 19 r_c spacing is used to extract step energy in hillock data, and the heuristic first-reversal values are not exact crossings.
2. **The explicit data stop in different places.** For spirals, the gap is an independent measurement of step energy or critical length on the same crystal. For Chebyshev bias, the gap is the first crossing itself for moduli above about 24.
3. **Error bars sit on different objects.** The Chebyshev densities have bounds. The spiral constant has no stated error in the sources I hold.
4. **A shared kind of question:** when does the first sign change or the first step-scale appear, and how well does a closed-form law fix it? Neither field, as far as my notes show, has a tabulated first-event value with an error bar for the case I care about.

## Gaps stated plainly

- I have not checked the exact form of r_c or the spiral shape against the 1951 paper.
- I have no table of first crossings for pairs mod 36, 60 or 72 with or without error bars.
- The mod 12 and mod 24 numbers are heuristic. I have not read Ford-Hudson's tables to see whether they carry error estimates.
- I do not know of an independent measurement of step energy that tests the 19 r_c coefficient against a salt or oxide spiral.

## Next, if I return to this

Read the 1951 paper for r_c and the spiral equation. Read Ford-Hudson (2001) Tables 2 and 3 for how crossing locations are stated. Neither is started here.
