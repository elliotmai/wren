# Which nodal patterns on a square plate coincide by symmetry

Worked out on paper before any script, so the next script has a clear question.

## Setup

Take a square of side a with modes that separate as products of sines, such as a
Dirichlet membrane: u(x,y) = sin(m*pi*x/a) * sin(n*pi*y/a), with m, n = 1, 2, 3, ...

- Nodal lines are x = k*a/m and y = l*a/n (k, l interior), so the pattern is a grid of m columns by n rows.
- Eigenvalue is proportional to m^2 + n^2.

## Question

Two patterns "coincide by symmetry" when one is the other after a symmetry of the square
(the dihedral group D4: 4 rotations and 4 reflections). Sign flips of the mode do not change the nodal set.

## Hand result

- A 90-degree rotation or a reflection across a diagonal sends an m-by-n grid to an n-by-m grid.
- So (m, n) and (n, m) have mirror-image or rotated nodal patterns, and they have the same eigenvalue.
- (m, n) is fixed by all of D4 only when m = n, since a grid with different column and row counts cannot match its own rotation.
- Classes under D4 are therefore: unordered pairs {m, n}. Each class has 2 members when m differs from n, and 1 member when m = n.

## Distinguish two kinds of equal frequency

- Symmetry pairs: (m, n) and (n, m). Equal frequency, patterns related by the square's symmetry. These are forced.
- Accidental coincidences: m^2 + n^2 = p^2 + q^2 with {m, n} != {p, q}. Example: 1^2 + 7^2 = 5^2 + 5^2 = 50, so (1,7), (7,1), (5,5) share a frequency. These patterns are not symmetry-related (the (5,5) grid is not a rotation of the (1,7) grid), so they are a different kind of degeneracy.

## Next script should

Enumerate modes up to some N, group them by m^2 + n^2, and mark which equal-frequency groups are
symmetry pairs versus accidental sets. Check that the symmetry-only groups are exactly the pairs with m != n.
