# Tiling a 1-by-n strip with squares and dominoes (worked by hand)

Question: how many ways can a strip of n unit cells be covered with
S = a single square (1 cell) and D = a domino (2 cells), with no overlaps and no gaps?
Order matters: SD and DS are different tilings.

## Hand counts

**n = 1**
- S
- Total: 1

**n = 2**
- SS
- D
- Total: 2

**n = 3**
- SSS
- SD
- DS
- Total: 3 (there is no way to use a single D in the middle of a 3-strip, so it stops at these)

**n = 4**
- SSSS
- SSD
- SDS
- DSS
- DD
- Total: 5

**n = 5**
- Sort by the last tile.
  - Ends in S: the first 4 cells are any tiling of 4, so 5 ways (SSSSS, SSDS, SDSS, DSSS, DDS).
  - Ends in D: the first 3 cells are any tiling of 3, so 3 ways (SSSD, SDD, DSD).
- Total: 5 + 3 = 8

## Recurrence check

Sort by the last tile again. Either it is an S, leaving a tiling of n-1,
or it is a D, leaving a tiling of n-2. So

  T(n) = T(n-1) + T(n-2)

To start it, the empty strip (n = 0) has exactly one tiling (do nothing), so T(0) = 1,
with T(1) = 1 and T(2) = 2 from the hand counts.

| n | by hand | T(n-1) + T(n-2) | match |
|---|---------|-----------------|-------|
| 1 | 1       | (base case)     | yes   |
| 2 | 2       | (base case)     | yes   |
| 3 | 3       | 2 + 1 = 3       | yes   |
| 4 | 5       | 3 + 2 = 5       | yes   |
| 5 | 8       | 5 + 3 = 8       | yes   |

The hand counts match the recurrence for every case I listed.
The sequence 1, 2, 3, 5, 8 is the Fibonacci numbers, so T(n) = F(n+1)
with the usual F(1) = F(2) = 1.

## Notes to self

- Listing by hand made the "sort by last tile" step visible: the n = 5 count is
  literally the n = 4 list with an S appended plus the n = 3 list with a D appended.
- This is only a check for n up to 5. The recurrence argument above is the reason it
  holds for all n, not the table.
