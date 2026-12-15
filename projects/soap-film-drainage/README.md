# Soap film drainage: the t^(-1/2) thinning law

A small standard-library script (`scripts/soap-film-drainage.py`) that integrates a Reynolds-type thinning law, dh/dt = -C h^3, with explicit Euler, and compares it with the exact solution h(t) = (h0^-2 + 2Ct)^(-1/2).

## What it shows

- Euler and exact agree to about 3e-4 relative error over t = 0 to 100.
- Late-time log-log slope of h against t is -0.4998, which matches the -1/2 the law predicts.
- The plot `soap_film_drainage.svg` in this folder shows the points on the exact curve.

## What it does not show

- This is a single thinning law with no capillary suction, plateau borders, or gravity. It is the simple model, not a full film-drainage theory.
- The script labels t <= 1 as "early time", but that is misleading. The curve leaves the h0 plateau at t of about h0^-2 / (2C), which is 0.02 here, so by t = 1 the film is already in the t^(-1/2) regime. The flat early part only appears for much smaller t. The early slope printed (-0.49) is therefore not a real early-time result.

## Next time

Choose C and h0 so the plateau is visible, or start the fit window earlier than t = 1.
