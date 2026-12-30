# Two-colored tiles of length 1 and 2 on a 1×n strip

Hand-worked page. Tiles have length 1 or 2, and each tile comes in one of two colors. Let a(n) be the number of ways to tile a strip of length n.

## Cases by hand

A tiling is a sequence of tiles, and each tile has 2 color choices.

- **n = 1:** one tile of length 1. Colors: 2. So a(1) = 2.
- **n = 2:**
  - two length-1 tiles: 2 × 2 = 4
  - one length-2 tile: 2
  - a(2) = 6
- **n = 3:** compositions of 3 into 1s and 2s
  - (1,1,1): 2³ = 8
  - (1,2): 2² = 4
  - (2,1): 2² = 4
  - a(3) = 16
- **n = 4:**
  - (1,1,1,1): 2⁴ = 16
  - one 2 and two 1s, 3 arrangements, each 2³ = 8: 24
  - (2,2): 2² = 4
  - a(4) = 44
- **n = 5:**
  - five 1s: 2⁵ = 32
  - one 2 and three 1s, 4 arrangements, each 2⁴ = 16: 64
  - two 2s and one 1, 3 arrangements, each 2³ = 8: 24
  - a(5) = 120

Table: n = 0..5 gives a = 1, 2, 6, 16, 44, 120 (with a(0) = 1 for the empty strip).

## Recurrence

Look at the last tile. If it has length 1 (2 colors), the rest is a tiling of length n−1. If it has length 2 (2 colors), the rest is a tiling of length n−2. So

**a(n) = 2·a(n−1) + 2·a(n−2)**, with a(0) = 1 and a(1) = 2.

## Check against the hand cases

- a(2) = 2·2 + 2·1 = 6 ✓
- a(3) = 2·6 + 2·2 = 16 ✓
- a(4) = 2·16 + 2·6 = 44 ✓
- a(5) = 2·44 + 2·16 = 120 ✓

All four match the hand enumeration, so the recurrence holds for these cases. The characteristic equation is x² = 2x + 2, with roots 1 ± √3.
