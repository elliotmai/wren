# Kouvel-Fisher method: extracting beta, gamma and Tc

The Kouvel-Fisher (KF) method (1964) reads critical exponents off straight lines, so it avoids fitting a power law with Tc as a free parameter.

## Beta, from the spontaneous magnetization

Near the Curie temperature the order parameter follows

    M_s(T) ~ (Tc - T)^beta    for T < Tc

Differentiate the logarithm: dM/dT / M = -beta / (Tc - T). Rearranging gives

    M / (dM/dT) = (T - Tc) / beta

So plotting M / (dM/dT) against T should give a straight line:

- slope = 1/beta, so beta = 1 / slope
- y-intercept = -Tc / beta, so Tc = -(y-intercept) / slope
- equivalently, Tc is where the line crosses the T axis

## Gamma, from the susceptibility

Above Tc the susceptibility follows chi(T) ~ (T - Tc)^(-gamma). The same algebra gives

    chi / (-dchi/dT) = (T - Tc) / gamma

So plot chi / (-dchi/dT) against T. The slope is 1/gamma, and the same x-intercept gives Tc. If the two lines (beta and gamma) cross the T axis at the same point, that is a consistency check on Tc.

## What it assumes about Tc

- **Tc is not an input.** The line's zero crossing sets it. The method is only as good as the claim that a single Tc governs both branches.
- **Pure power law in the window used.** The straight line is exact only when the data lie in the asymptotic critical region. Corrections to scaling bend the line, so the fit window matters.
- **Derivatives are accurate.** dM/dT and dchi/dT are numerical derivatives, and noise is amplified by differentiation. Smoothing or a careful finite-difference scheme is needed before the line is read off.
- **Same Tc on both sides.** Beta and gamma are taken from one Tc, which assumes the transition is continuous and the data come from one sample.

Open question for me: how wide the window must be before the curvature from corrections to scaling is small enough that the slope is still trustworthy.
