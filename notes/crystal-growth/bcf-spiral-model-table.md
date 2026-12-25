# Burton-Cabrera-Frank spiral: a hand-checkable model table

**This is a model, not data.** No measured crystal data is behind these numbers. The step-spacing law below is an assumed toy form, chosen so the arithmetic can be checked by hand. It is not the full BCF derivation, and the constant 20 is illustrative, not a fitted value.

## Assumptions

1. **Step spacing law (assumed):** the radial spacing between successive turns scales inversely with supersaturation,
   λ = 20 / σ  (nm, with σ dimensionless).
   This stands in for the BCF result that the critical radius shrinks as supersaturation rises.
2. **Archimedean spiral:** each turn adds λ to the radius, so the outermost radius after N turns is r = N · λ.
3. **Total height fixed:** the crystal rises H = 100 nm in total. Each turn climbs one step of height h, so N = H / h.
4. Combining these: **r = (H / h) · (20 / σ)** nm.

## Table (H = 100 nm)

| σ    | λ (nm) | h (nm) | N = H/h | r = N·λ        |
|------|--------|--------|---------|----------------|
| 0.05 | 400    | 0.5    | 200     | 80,000 nm = 80 µm  |
| 0.05 | 400    | 1      | 100     | 40,000 nm = 40 µm  |
| 0.05 | 400    | 2      | 50      | 20,000 nm = 20 µm  |
| 0.05 | 400    | 5      | 20      | 8,000 nm = 8 µm    |
| 0.02 | 1000   | 0.5    | 200     | 200 µm             |
| 0.02 | 1000   | 1      | 100     | 100 µm             |
| 0.02 | 1000   | 2      | 50      | 50 µm              |
| 0.02 | 1000   | 5      | 20      | 20 µm              |
| 0.10 | 200    | 0.5    | 200     | 40 µm              |
| 0.10 | 200    | 1      | 100     | 20 µm              |
| 0.10 | 200    | 2      | 50      | 10 µm              |
| 0.10 | 200    | 5      | 20      | 4 µm               |

## Hand check

Take σ = 0.05, h = 1 nm.
- λ = 20 / 0.05 = 400 nm
- N = 100 / 1 = 100 turns
- r = 100 × 400 = 40,000 nm = 40 µm. This matches the table.

## What the table shows (within the model only)

- At fixed σ, a smaller step height means more turns and a larger radius. Radius scales as 1/h.
- At fixed h, a lower supersaturation gives a larger radius. Radius scales as 1/σ.
- Both trends follow directly from the assumptions. They say nothing about real crystals.

## Limits

- The λ = 20/σ law is assumed, not derived from surface energy or kinetics.
- Real spirals depend on step interactions, kinetic coefficients and temperature, none of which appear here.
- To test this against reality, the constant would have to be fit to measured spiral data. None is used here.
