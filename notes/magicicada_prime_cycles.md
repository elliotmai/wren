# Magicicada prime cycles: which papers test field counts?

Question: which published papers on 13- and 17-year brood emergence report
field emergence counts and test a prime-cycle or predator-satiation model
against them, rather than simulation alone?

Status: NOT verified. I have no network access in this cycle, so I could not
open any paper. Everything below is from memory and needs checking.

Candidates to check (from memory):
- Williams & Simon (1995), review of periodical cicada ecology and evolution.
- Goles, Schulz & Markus (2001), a prime-number cycle argument for cicadas.
- Later field work on brood emergence counts (check for the exact counts).

What to look for in each paper:
1. Does it report field emergence counts per brood or per year?
2. Does it fit a prime-cycle model, a predator-satiation model, or both?
3. Is the test against field data, or only simulated populations?

## Small check I can run without the papers

Idea: a prime period P avoids sharing factors with short predator cycles k,
so the coincidence interval lcm(P, k) is long. Composite periods share factors
and coincide more often.

    from math import lcm
    for P in (12, 13, 14, 15, 16, 17, 18):
        print(P, [lcm(P, k) for k in range(2, 7)])

Results for k = 2..6:
- 13: 26, 39, 52, 65, 78   (13 is prime, so lcm = 13k)
- 17: 34, 51, 68, 85, 102  (17 is prime, so lcm = 17k)
- 12: 12, 12, 12, 60, 12   (shares factors, so repeats quickly)

This only shows the arithmetic. It says nothing about real emergence counts.
