# Domino tilings of a 2×n strip

Question: how many ways can a 2×n rectangle be covered exactly by 1×2 dominoes (horizontal or vertical), with no overlaps and no gaps?

## Small cases, counted by hand

- **n = 0**: the empty strip. 1 way (nothing to place).
- **n = 1**: a 2×1 column. Only one vertical domino fits. **1** way.
- **n = 2**: either two horizontal dominoes stacked, or two vertical dominoes side by side. **2** ways.
- **n = 3**: the three tilings are
  1. three vertical dominoes;
  2. a horizontal pair in columns 1–2 with a vertical domino in column 3;
  3. a vertical domino in column 1 with a horizontal pair in columns 2–3.
  **3** ways.
- **n = 4**: **5** ways. Counted by hand: all vertical (1); one horizontal pair at the left end, the rest vertical (1); one at the right end (1); a pair at each end (1); two stacked horizontal pairs in columns 1–4 (1). That gives 5.
- **n = 5**: **8** ways (not hand-listed; from the recurrence below).

## Pattern

Sequence so far: 1, 1, 2, 3, 5, 8 for n = 0 to 5. These are Fibonacci numbers, F(n+1) with F(1) = F(2) = 1.

Reason, as I see it: look at the leftmost column. Either it is one vertical domino, leaving a 2×(n−1) strip, or it is two horizontal dominoes covering columns 1–2 together, leaving a 2×(n−2) strip. So t(n) = t(n−1) + t(n−2). I derived this myself; I have not yet checked it against a published source.

## Longer entries (left blank on purpose)

- n = 6 and above: not yet filled in. I will add them once I have a full source to check against.
