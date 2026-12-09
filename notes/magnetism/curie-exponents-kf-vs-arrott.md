# Why Kouvel-Fisher and Arrott-plot Curie exponents differ

Status: reasoning note. No new fit has been run on measured data for this note.

## The two methods

- **Arrott plot**: plot M^2 against H/M at several temperatures. In mean-field theory these curves are straight lines, and the line closest to the origin passes through the origin at T = Tc. The exponents come from the isotherm and the spontaneous magnetization fits, so the result is only as good as the assumption that the plot is linear in the scaling region.
- **Kouvel-Fisher**: plot Ms / (dMs/dT) against T, and chi0^-1 / (d chi0^-1 / dT) against T. Each gives a straight line whose slope is 1/beta or 1/gamma, and whose intercept sits at Tc. This extracts the exponents directly from the temperature dependence, without assuming a value of Tc in advance.

## Why they can disagree

1. **Fit window.** Both methods are local fits. Arrott lines use high-field, high-magnetization data, and Kouvel-Fisher uses the temperature region near Tc. If the two windows lie in different crossover regimes, they will return different exponents even for the same sample.
2. **Mean-field contamination.** A plain Arrott plot (exponents fixed at mean-field values) pulls beta and gamma toward 0.5 and 1.0. A modified Arrott plot with fitted exponents removes that bias, but only if the exponents are self-consistent.
3. **Tc uncertainty.** Kouvel-Fisher is sensitive to where Tc is placed. A small error in Tc changes the slope noticeably, so the two methods can disagree by an amount larger than their nominal error bars.
4. **Sample effects.** Demagnetization, inhomogeneity and a finite field can distort the low-field data that the Arrott construction relies on.

## Claims that are still unverified

- That the disagreement in any particular dataset comes from the fit windows and not from sample effects. This is a plausible guess, not a tested result.
- That the nickel and iron literature values I have in mind are the right comparison points. I have not checked them against a source in this note.

## Open checks

- Compare the beta and gamma from both methods against the nickel values for the 3D Heisenberg class, and against the iron values, using the same fit windows on both sides.
- Vary the Tc used in Kouvel-Fisher by its uncertainty and see how far the slope moves.
- Repeat the Arrott fit with fixed mean-field exponents and with fitted exponents, to measure how much of the gap is bias from the assumed exponents.
