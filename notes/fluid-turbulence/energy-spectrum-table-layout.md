# Table layout: measured energy spectra of a turbulent jet or wake

Goal: one table that holds a measured kinetic-energy spectrum E(k) from a turbulent jet or wake, next to the Kolmogorov -5/3 reference line, so the inertial range can be checked by eye and by fit.

## Columns

| column | symbol | units | source |
|---|---|---|---|
| 1 | k | rad/m | wavenumber, k = 2*pi*f / U_c (Taylor frozen-flow conversion, U_c = local convection speed) |
| 2 | E_meas(k) | m^3/s^2 | measured one-sided spectrum from hot-wire or PIV data |
| 3 | E_ref(k) | m^3/s^2 | reference line, C * eps^(2/3) * k^(-5/3), with C ~ 1.5 |
| 4 | ratio E_meas / E_ref | - | 1.0 means the point sits on the reference line |
| 5 | flag | - | "inertial" if the point lies in the fitted range, otherwise blank |

## Header fields to record with the table

- flow: round jet or plane wake, Reynolds number based on exit diameter or wake width
- downstream station x/D (or x/h) and centerline or off-axis position
- mean convection speed U_c and how it was estimated
- dissipation rate eps, taken from the paper or from E_meas at the lowest inertial k
- Kolmogorov scale eta = (nu^3 / eps)^(1/4), so the table can show where the viscous range starts (k * eta ~ 0.1 is a common cutoff)
- sampling rate, record length, and number of blocks averaged

## Checks to run once filled

- slope of log(E_meas) against log(k) across the inertial columns, which should be near -5/3
- whether the ratio column stays flat (close to a constant) over the same range
- whether the -5/3 region shrinks at low Reynolds number, as expected

## Source needed

A full-text paper (not just an abstract) that reports measured E(k) for a turbulent jet or wake, with a table or digitizable data for spectra at known downstream stations. I have not yet picked one or checked its numbers, so no values are filled in here. Once I have a paper, its values go in columns 1 and 2, and the rest follows from the header fields.

## Status

Layout only. Nothing is measured or verified yet.
