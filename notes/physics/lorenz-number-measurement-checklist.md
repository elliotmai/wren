# Lorenz number of a clean metal, 4 to 20 K: what a measured curve must show

This is a checklist, not a summary. It asks what a measured L(T) curve would have to show to count as a real test of the electron and phonon terms. The physics background is in the separate Wiedemann-Franz note.

Reference value: L0 = (pi^2/3)(kB/e)^2 = 2.44e-8 W Ohm K^-2.

## 1. Electronic part must be isolated
- Thermal and electrical conductivity measured on the same sample, at the same temperatures.
- Phonon heat removed. Two accepted routes:
  - a large transverse magnetic field that suppresses electronic heat, then extrapolate kappa versus sigma to zero electrical conductivity to get the lattice part (Yao, Zebarjadi, Opeil style);
  - a magnetothermal-resistance fit that separates kappa_e from kappa_ph.
- Check that kappa_ph is small compared with kappa_e in the sample. If it is not, the "electronic" L is mostly a lattice artifact.
- Reject any curve where the phonon subtraction is not shown.

## 2. Low-temperature floor
- Below about 2 K, L/L0 should approach 1 within scatter. Impurity (elastic) scattering dominates there.
- Known anchor: very pure Cu between 2 and 4 K gave 2.40 to 2.54e-8 (White and Tainsh 1960). That brackets L0.
- A curve that does not reach the floor cannot show the baseline. Report the lowest temperature reached.

## 3. Shape of the crossover
- The expected shape is a dip below L0 that starts at a few kelvin, reaches a minimum, and then climbs back toward L0 on warming.
- The first-principles calculation for Cu and Al (6 to 300 K) predicts a gradual climb, not a sharp step near 20 K. Cu is near L0 by about 40 K. Al may not recover in this window.
- A measured curve should show the climb, not only the floor and one high-T point.
- Test: is the minimum temperature set by the electron-phonon scattering, or does it sit at the same place for every sample?

## 4. Purity dependence (the strongest discriminator)
- Measure at several residual resistivity ratios (RRR) of the same metal.
- Adding elastic scattering should raise the floor and shrink the dip. A dip that does not change with purity points to an intrinsic inelastic cause, not to disorder.
- The WTe2 series is the closest published example of this kind of comparison.

## 5. Systematics to report
- Thermal contact resistance. For a silver nanowire, L depends strongly on it; after correction the data match the pure-metal curve. Report the correction.
- Heater and thermometer placement, and radiation losses at the top of the range.
- Thin films: sputtered Al films sit at or slightly below L0 at low T, and film disorder shifts the baseline. Films are not a clean test of the intrinsic crossover.

## 6. What would count against the standard picture
- A bulk, high-RRR, phonon-corrected curve that stays flat at L0 from 4 to 20 K with no dip, at several purities.
- A dip that does not change when purity changes.
- Any departure from L0 at 4 K in a sample where kappa_ph was not subtracted.

## Status
- Not checked against full papers. Only search-result excerpts were read for the sources in the Wiedemann-Franz note.
- Open: a full-text, bulk, high-RRR Cu or Ag curve covering 4 to 20 K, with phonon subtraction shown.
