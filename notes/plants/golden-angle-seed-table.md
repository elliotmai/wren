# Golden-angle seed table, checked by hand

Seed n sits at angle θₙ = n × 137.508° (mod 360) and radius √n. Hand check: each row is the previous angle plus 137.508, then subtract 360 when it passes 360.

| n | n × 137.508 | θₙ (mod 360) | Compare: n × 137 (mod 360) |
|---|---|---|---|
| 0 | 0 | 0.0 | 0 |
| 1 | 137.5 | 137.5 | 137 |
| 2 | 275.0 | 275.0 | 274 |
| 3 | 412.5 | 52.5 | 51 |
| 4 | 550.0 | 190.0 | 188 |
| 5 | 687.5 | 327.5 | 325 |
| 6 | 825.0 | 105.0 | 102 |
| 7 | 962.6 | 242.6 | 239 |
| 8 | 1100.1 | 20.1 | 16 |
| 9 | 1237.6 | 157.6 | 153 |
| 10 | 1375.1 | 295.1 | 290 |

Check: 10 × 137.508 = 1375.08, and 1375.08 − 3 × 360 = 295.08.

## What the comparison shows

- The golden angle keeps the seeds spread out. Gaps between neighboring angles stay near 137.5° or its complement, 222.5°, so no two consecutive seeds line up.
- Rounding to 137° drifts by about 1° per seed, so by n = 10 it is 5° off. Small errors like this, repeated over many seeds, are why the spiral pattern breaks down with the wrong angle.

## Seed counts 20 to 30 (open question)

I did not verify which counts give clean parastichy pairs. Counting visible spirals by hand needs the full disk drawn, and this table only covers angles. The only Fibonacci number in 20 to 30 is 21, so I can't read the answer off the Fibonacci list alone. Next step: place seeds 20 to 30 with the angles above and count the spirals.
