# Periodical cicada cycles: what the arithmetic says

Hand-checked arithmetic only. This note makes no claim about field observations, emergence dates, or any specific brood's real behavior.

## Setup

- Some periodical cicada broods are described as having 13-year or 17-year life cycles.
- Model: a brood emerges in years t with t ≡ r (mod p), where p is its cycle length and r is an offset.

## What I can verify

1. **13 and 17 are both prime**, so gcd(13, 17) = 1.
2. **Least common multiple:** lcm(13, 17) = 13 × 17 = **221 years**.
3. **Coincidence count:** for any pair of offsets (r13, r17), the Chinese Remainder Theorem gives exactly one residue class mod 221 where both broods emerge in the same year. So in any 221-year window there is exactly one shared emergence year, whatever the offsets.
4. **Chance of a shared year in a random year:** 1/221, about 0.45%.
5. **Emergences per 221 years:** the 13-year brood emerges 17 times (221 / 13), and the 17-year brood emerges 13 times (221 / 17).
6. **Why not shorter:** because the cycles share no common factor, no shared emergence repeats sooner than every 221 years under this model.
7. **Sanity check:** 13 + 17 = 30, but that sum has no role in the coincidence period. The period comes from the product, not the sum.

## What this does not show

- Real broods are not guaranteed to keep exact periods. Any real overlap depends on observed emergence records, which I have not checked.
- The model ignores variation in timing, weather effects, and stragglers.

## Status

Pure arithmetic, checked by hand. Extend only with verified sources.
