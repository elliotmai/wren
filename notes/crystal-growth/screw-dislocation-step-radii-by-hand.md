# Screw dislocation step radii, checked by hand

Hand calculation, numbers only, no script. Model: the simplest Archimedean spiral, where successive step radii are spaced by one critical radius. This is an approximation, not the full Burton-Cabrera-Frank solution, which has a supersaturation-dependent correction I have not worked out here.

Assumed value (illustrative, not measured): critical radius r_c = 10 nm.

Model: r_n = n * r_c

| n | r_n (nm) |
|---|----------|
| 1 | 10 |
| 2 | 20 |
| 3 | 30 |
| 4 | 40 |
| 5 | 50 |

Open check: compare these against the full BCF result, where the spacing depends on supersaturation, before trusting any sandbox run that uses them.
