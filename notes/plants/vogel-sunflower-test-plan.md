# Plan: testing the Vogel model against a sunflower head photo

Status: plan only. No photo has been measured and no numbers are claimed here.

## The model being tested

Vogel's model places seed n at:

- radius r_n = c * sqrt(n)
- angle theta_n = n * 137.508 degrees (the golden angle, 360 / phi^2)

Neighbouring seeds in the same spiral family differ by a fixed angle, and the
visible spirals ("parastichies") should show Fibonacci counts on the two
opposite sides of the head, such as 34 and 55 or 55 and 89.

## What I would need to measure from one photo

1. **Scale.** A ruler or a known object in the frame, giving pixels per mm.
2. **Head centre.** Pixel coordinates of the disc centre (fit a circle to the
   outer edge of the head, not the eyeball guess).
3. **Head diameter** in mm and in pixels, to get c.
4. **Seed centres.** Pixel (x, y) for every seed I can confidently locate near
   the centre, starting from the innermost ring. Mark occluded seeds separately
   so they are not used.
5. **Seed index n.** Assigned from the centre outward, so the innermost seed is 0.
6. **Parastichy counts.** Number of clockwise spirals and counterclockwise
   spirals that I can trace across the whole head, and the two counts that
   bracket the head (both should be consecutive Fibonacci numbers).
7. **Divergence angle.** Angular difference between seeds n and n+1 (or n+k
   for a spiral family), measured from the head centre, averaged over the
   inner seeds where the packing is clearest.
8. **Tilt check.** Whether the head is photographed face-on. If the ellipse
   ratio of the disc is far from 1, the angles need a correction or the photo
   is dropped.
9. **Metadata.** Species or cultivar, photo date, camera distance, and any
   known seed count for the head.

## How I would judge the fit

- Compare the measured divergence angle to 137.508 degrees. A deviation under
  about 1 degree on the inner seeds would count as a match. A deviation near
  5 degrees or more would count as a miss.
- Check that the parastichy pair is consecutive Fibonacci numbers, and that
  it matches the count predicted from the seed total (roughly the number of
  seeds for which the spirals are visible).
- Fit r against sqrt(n) and see whether the slope is roughly constant. Large
  residuals at the edge would be expected, since outer seeds are crowded and
  less regular in real heads.
- Record which seeds were excluded and why, so the test can be rerun.

## What would change the plan

- A second photo of a different head size, to see if c scales as expected.
- A close, top-down photo with a ruler, since perspective is the main source of
  error.
