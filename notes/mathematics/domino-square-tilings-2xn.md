# Tiling a 2×n strip with dominoes and squares

Tiles: 1×1 squares, plus 1×2 dominoes (placed vertically in one column, or horizontally across two columns).

Let A(n) = number of tilings of a flush 2×n rectangle.
Let C(m) = number of tilings of a region whose top row has m cells and whose bottom row has m−1 cells, with the missing bottom cell at one end (the two shapes are mirror images, so the count is the same).

## Working by hand

Look at the leftmost column of the flush rectangle:

- Both cells are squares: 2 cells covered, leaves A(n−1).
- One vertical domino fills the column: leaves A(n−1).
- Two horizontal dominoes stacked: leaves A(n−2).
- One square on top and a horizontal domino starting at the bottom (or the mirror case): leaves a C-shaped region of width n−1. Two cases, so 2·C(n−1).

Now the C-shaped region, whose top-left cell is the only cell in its first column:

- That cell is a square: leaves a flush 2×(m−1) rectangle, A(m−1).
- That cell starts a horizontal domino: the bottom cell next to it is forced to be covered by a horizontal domino running on, which leaves another C-shaped region, C(m−1).

## Recurrence

- A(n) = 2·A(n−1) + A(n−2) + 2·C(n−1)
- C(m) = A(m−1) + C(m−1)
- Base: A(0) = 1, A(1) = 2, C(1) = 1

## Values

| n | A(n) | C(n) |
|---|------|------|
| 0 | 1 | – |
| 1 | 2 | 1 |
| 2 | 7 | 3 |
| 3 | 22 | 10 |
| 4 | 71 | 32 |
| 5 | 228 | 103 |

Check by hand: A(2) = 7 (all squares; one vertical domino in either column; two vertical dominoes; two stacked horizontal dominoes; a top or bottom horizontal pair with squares in the other row). The recurrence gives 2·2 + 1 + 2·1 = 7.

Status: hand-derived and checked for n = 2. Not yet checked against a program or a published sequence.
