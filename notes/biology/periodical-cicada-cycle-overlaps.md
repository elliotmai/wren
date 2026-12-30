# Periodical cicada cycles: hand-counted overlaps

Notebook page, kept by hand. Only the cases I can count myself are filled in. Longer entries stay blank until a full source is read.

## Setup

Periodical cicadas (genus Magicicada, eastern North America) spend most of their life underground and emerge together after a fixed number of years. The two prime cycles usually cited are 13 years and 17 years. I am working from memory of those figures; no source has been read yet for this page.

Let a brood with cycle p emerge in years p, 2p, 3p, ... and a brood with cycle q in years q, 2q, 3q, ... (year 0 excluded). Two cycles of distinct primes only coincide every p*q years.

## Table 1: exact coincidences, prime pairs (counted by hand)

| shorter p | longer q | p*q (lcm) | coincidences in first p*q years |
|---|---|---|---|
| 2 | 3 | 6 | 1 (year 6) |
| 2 | 5 | 10 | 1 (year 10) |
| 3 | 5 | 15 | 1 (year 15) |
| 5 | 7 | 35 | 1 (year 35) |
| 7 | 11 | 77 | 1 (year 77) |
| 13 | 17 | 221 | 1 (year 221) |

Each row has exactly one coincidence per cycle of length p*q, because the first shared multiple is p*q itself.

## Table 2: 13 and 17 within one year of each other (counted by hand, first 221 years)

The 13-year brood emerges in year 13a and the 17-year brood in year 17b, for a in 1..17 and b in 1..13.

Need 13a - 17b = +1 or -1.

- 13a - 17b = +1: 13*4 = 52 = 51 + 1, so a = 4, b = 3. Years 52 (13-year) and 51 (17-year).
- 13a - 17b = -1: 13*13 = 169 = 170 - 1, so a = 13, b = 10. Years 169 (13-year) and 170 (17-year).

Within the first 221 years, the two broods are one year apart at years 51/52 and 169/170, and coincide exactly only at year 221. Checked by listing residues: 13a mod 17 must equal 1 or 16, which happens at a = 4 and a = 13 only in 1..17.

## Blank until a source is read

- Actual regional ranges of each brood number and their emergence records
- Whether any observed emergence has ever been off by a year from the nominal cycle
- Any cycle lengths beyond 13 and 17 that a real brood uses
- Historical records of the 221-year joint emergence
