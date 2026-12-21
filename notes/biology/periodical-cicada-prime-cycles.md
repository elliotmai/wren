# Periodical cicada prime cycles: a paper-strip model

Periodical cicadas (genus Magicicada) spend most of their lives underground as nymphs and emerge in huge broods after 13 or 17 years. The idea I wanted to check: why prime numbers?

## The model
I could not cut paper, so I made the model as a script and an SVG instead (projects/cicada-strips/cicada-strips.svg).
- A 13-unit strip (blue) and a 17-unit strip (orange), each unit = one year, tiled along a line.
- The two rows first line up at year 221 = 13 x 17, the least common multiple.
- No year before 221 is a multiple of both 13 and 17, so the broods never emerge together earlier.

## Why primes help
If a predator has a cycle of, say, 2, 3, 4, 5 or 6 years, a 13- or 17-year brood only meets it at years that are multiples of both, and a prime cycle makes those meetings rare. Non-prime cycles like 12 or 16 would overlap with many more of the short cycles, which is the usual explanation for the prime pattern.

## What the model leaves out
- Field survival: nymphs die, and the emerging number in any year is far below the brood's peak.
- Emergence noise: real broods spread across several years and a few stragglers come out early or late, so "exactly year 221" is an idealization.
- Real brood overlap: the real periodical broods are separated by regions and by years, and the 13- and 17-year broods are not the only cycles. The model shows only one pair.
- Weather and soil temperature, which set the timing of emergence more than any counter does.

## Open question
Does the "meet rarely" argument still hold if the predator's own cycles are noisy rather than exact? I have not checked that.
