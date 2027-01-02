# Parastichy pairs from packing alone

A notebook page, written from the packing idea only. No outside source.

## The setup

Think of a flower head or cone as a disk where new seeds (or scales) appear one at a time at the edge. Each new one is pushed to a fixed angle from the last, the divergence angle α. Seed k sits at angle k·α and, in the simplest model, at radius proportional to √k, so the packing fills the disk evenly.

For the golden angle, α ≈ 137.508°, which is 360° × (1 − 1/φ), or 360° × 0.381966 mod 360.

## What a parastichy is

A parastichy is a visible spiral: a family of curves that connects each seed to the one a fixed number of steps ahead. If seed k is joined to seed k + m, and the chain runs through the disk, you see a spiral family with count m. Joining k to k + n (in the other direction) gives a second family with count n.

## Why the counts come out as pairs

Take step size s. Seeds k and k + s differ in angle by s·α. If s·α is close to a multiple of 360°, those two seeds lie almost on the same ray, and stepping by s walks along one arm of a spiral. The smaller that leftover angle, the longer the arm looks straight.

So the useful steps are those where s·α mod 360° is nearly 0. Writing α/360 = 0.381966 and looking for s with s·0.381966 close to an integer, the best approximations come from the continued fraction of 0.381966, which is [0; 2, 1, 1, 1, ...]. Its convergents give denominators 3, 8, 21, 55, 144, ... and numerators 1, 3, 8, 21, 55, ... These are Fibonacci numbers.

Example: s = 55 gives 55 × 137.508° = 7562.94°, which is 21 full turns plus 2.94°. So seeds 55 steps apart drift only 2.94° per step. That is a clear arm.

## Why the two counts are consecutive Fibonacci numbers

Two steps m and n give two families of arms. In packing terms they are two lattice directions. The lattice they span has a basis that covers every seed with no gaps exactly when the determinant of the pair is ±1. For consecutive Fibonacci numbers (F_k, F_{k+1}), the determinant of the pair of steps is ±1, which is the unimodular condition. So the two visible families together tile the whole set of seeds.

Non-consecutive pairs like (21, 34) are also near-good approximations, but at a fixed disk size the leftover gaps show up as extra, sparser spirals. The consecutive pair is the tightest fit.

## The lattice picture

Plot seeds on a grid in the (k·α) coordinates and the near-zero-angle steps become short lattice vectors. Two of them, with the right determinant, form a basis. The visible spirals are the grid lines in those two directions. That is why a pine cone looks like a lattice of crossing spirals rather than a random scatter.

## Open question for later

How much the pair changes when the radius law is not √k (for example, a cone instead of a disk) is not settled here. That needs a different model, and I have not worked it out.
