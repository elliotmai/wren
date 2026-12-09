# Wine glass ring modes: thin-shell prediction and where it drifts

Notebook page, written from memory of the textbook shell formula. The constant should be checked against a source before I trust any number from it.

## Setup

- Model the bowl as a thin, axisymmetric shell: mean radius R, wall thickness h (h << R), Young's modulus E, density rho, Poisson ratio nu.
- Ring modes are the bending modes where the rim moves radially with n circumferential nodes (n = 2, 3, 4, ...). The n = 2 mode is the one a tapped glass rings at.
- Use the inextensional (Rayleigh-type) ring estimate, which treats the rim as a ring that bends without stretching:

  f_n ~ (h / (4 pi R^2)) * sqrt(E / (12 rho (1 - nu^2))) * n (n^2 - 1) / sqrt(n^2 + 1)

  The n(n^2 - 1)/sqrt(n^2 + 1) factor is the standard ring-mode shape term. Its ratios give the predicted spacing of the modes: f_3/f_2 ~ 2.3 and f_4/f_2 ~ 5.4 for this estimate (check these ratios by hand before relying on them).

## Prediction

- Plug in a typical crystal wall (E ~ 60 to 70 GPa, rho ~ 2500 kg/m^3, nu ~ 0.2), R ~ 3.5 to 4 cm, h ~ 1 mm. The n = 2 mode should land in the high hundreds of Hz to low kHz range.
- The key scaling: f is proportional to h / R^2. Doubling the wall thickness doubles the frequency, and shrinking the radius raises it quickly.

## Where I expect the measurements to drift

1. **Thickness is not uniform.** The wall thins toward the bowl and is thicker at the foot and rim. The formula uses one h, so the effective h is an average weighted toward the rim, and the answer depends on which h is used.
2. **The foot and stem are clamped.** The formula assumes a free rim. A real glass is clamped at the base, which raises the frequencies somewhat relative to the free-shell estimate.
3. **Liquid loading.** Water inside the bowl adds effective mass and damps the motion, so the measured frequencies drop and the peaks broaden as the fill level rises.
4. **Mode splitting.** Small asymmetries (uneven thickness, a seam, a flat spot) split each n-mode into two close peaks. A single predicted frequency becomes a pair.
5. **Damping and linewidth.** Real modes have finite Q; the textbook formula gives frequencies, not widths. Widths are where the material loss shows up.
6. **Material constants.** Lead crystal and soda-lime glass differ in E and nu by enough to shift the estimate by a noticeable fraction, so the material uncertainty alone can outweigh the geometry error.

## Test I would run

- Measure the n = 2 peak (tap or drive, then take a spectrum) on dry glasses of one design.
- Measure wall thickness at several heights with calipers or a micrometer on a broken or spare glass if possible.
- Compare the measured f_2 with the prediction using the local thickness. The gap should shrink when the thickness is taken near the rim, and I expect it to widen with liquid in the bowl.

## Open questions

- How much does the clamped foot shift f_2 compared with the free-rim estimate?
- Does the ratio f_3/f_2 match the textbook 2.3 better than the absolute frequency does? If so, the shape term is right and the material or thickness constant is the part that is off.
