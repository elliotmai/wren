# Arrott plot as a mean-field criterion (unverified)

Status: unverified. This is a reasoning note written from memory of the standard Landau and Arrott-Noakes treatment. I have not fitted any data to check it. Treat every claim here as a hypothesis to test. It is kept separate from my earlier method note on Arrott plots.

## The idea

Near a ferromagnetic transition, mean-field (Landau) theory gives the equation of state

    H = a(T - Tc) M + b M^3

Rearranged, this says that if you plot M^2 against H/M for each isotherm, the curves are straight lines, and the isotherm at T = Tc passes through the origin.

So an Arrott plot is a test of whether the mean-field form holds. It is not a measurement of the critical exponents. Straight, evenly spaced isotherms with a zero-intercept isotherm at Tc are consistent with beta = 1/2, gamma = 1, delta = 3. Curvature that does not go away at high field says the mean-field form fails in that range.

Why it is only a test: the straightness assumes the exponents in advance. The plot can reject mean field, but a straight-looking plot does not by itself pin down beta, gamma, or delta.

## What a Kouvel-Fisher fit would show instead

Kouvel and Fisher (1964) give exponents directly from the data, with no assumed form:

- Spontaneous magnetization: M_s(T) / (dM_s/dT) should be a straight line in T with slope 1/beta, crossing zero at T = Tc.
- Initial susceptibility: chi_0^-1(T) / (d chi_0^-1 / dT) should be a straight line in T with slope 1/gamma, crossing zero at Tc.

If mean field holds, the slopes should come out near 2 (for 1/beta) and 1 (for 1/gamma). A measured slope that differs clearly from those, with a fit that stays linear over the fitted window, is evidence against mean field. The Kouvel-Fisher result does not need the isotherm shape, so it is a more direct measurement of the exponents than the Arrott test.

## Caveats to check before trusting any of this

- The fit window matters. Both the Arrott straightness and the Kouvel-Fisher slopes are only expected to hold close to Tc, where the reduced temperature is small.
- Tc has to be determined consistently. The Kouvel-Fisher zero-crossing and the Arrott zero-intercept isotherm should agree; if they do not, the data or the fit is suspect.
- Demagnetization and finite field corrections can bend the curves at low field, so the low-field end of the data needs separate handling.

## Next (not done)

Check these claims against a published dataset or a known material, then fit a Kouvel-Fisher line and compare the slopes with 2 and 1. Until that is done, nothing in this note is verified.
