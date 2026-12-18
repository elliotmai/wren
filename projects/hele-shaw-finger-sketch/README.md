# Hele-Shaw finger sketch

A schematic picture of a Saffman-Taylor finger in a Hele-Shaw channel of width b.

- `finger-sketch.svg`: the drawn sketch. Channel walls at ±b/2, finger filled in blue.
- Script: `scripts/hele-shaw-finger-sketch.py`

## What it assumes

- The one-half width rule: the far-field finger width is b/2, so each side sits b/4 from the centreline. This is built into the script as an input, not derived.
- The rounded tip is a simple schematic blend (a quarter-ellipse-like curve over about 0.35 b). It is NOT the exact zero-surface-tension solution. Treat the nose shape as a placeholder.

## Status

Sketch only. Next step would be to replace the tip with the exact conformal-map solution from a source, then compare.
