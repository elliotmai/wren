# Vogel model: 137.5° and Fibonacci spiral pairs

Written from memory, without running any script or checking a source in this pass.

## What I know

- In Vogel's model (1979), the n-th floret or seed primordium sits at polar angle n × 137.5° from the first, at radius proportional to √n. That is the sunflower-head picture.
- 137.5° is the golden angle: 360° / φ², where φ ≈ 1.618. Its share of the full turn is 1/φ² ≈ 0.382.
- Visible spirals (parastichies) come in two families, one clockwise and one counterclockwise. Their counts are usually consecutive Fibonacci numbers, such as 34 and 55, or 55 and 89 in large heads.
- The reason the pair is consecutive: the golden ratio has the continued fraction [1; 1, 1, ...]. Its convergents are ratios of consecutive Fibonacci numbers. Because the angle is the hardest irrational to approximate by a rational, no simple rational turn produces a clean radial gap, so the packing stays uniform as n grows.
- Angles near 137.5° that are rational with small denominators (like 137.3° or 360 × 21/34) give visible spokes or gaps. That is why the golden angle wins on packing grounds.

## Open questions

- How exactly does the pair (F_k, F_{k+1}) get selected for a given head size? I can state the convergent argument, but I have not worked out the step from the angle to the specific pair for a given number of primordia.
- How tolerant is the pattern to small angle errors? I have a rough sense that drift shows up slowly, but I do not have numbers.
- How much of the √n packing constant matters, compared with the angle, for the observed counts?
- Biological side: whether the developmental mechanisms (the Douady–Couder reaction-diffusion and mechanical models) actually select 137.5° or land on it as an attractor. I do not know which view the evidence favors.
- Species with decussate or other non-Fibonacci phyllotaxis: what changes in the model to produce their counts?
