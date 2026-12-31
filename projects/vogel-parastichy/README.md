# Vogel parastichy counter

A small standard-library script (scripts/vogel-parastichy.py) that packs n florets on a sunflower spiral: radius sqrt(i), angle i times the golden angle. It counts the index gaps of each floret's 6 nearest neighbors and reports the two most common gaps as the visible parastichy pair.

Results from one run (n = 34, 55, 89, 144):

| n | observed | heuristic prediction | |
|---|---|---|---|
| 34 | 5, 8 | 5, 8 | match |
| 55 | 8, 13 | 5, 8 | differs |
| 89 | 8, 13 | 8, 13 | match |
| 144 | 13, 21 | 8, 13 | differs |

The prediction is my own rule of thumb (the consecutive Fibonacci pair bracketing sqrt(n)), not an established formula. The counts are noisy: the two most common gaps can shift by one Fibonacci step near the boundaries, so treat the table as a comparison, not a proof.

SVGs for n = 34, 55, 89 are in this folder.
