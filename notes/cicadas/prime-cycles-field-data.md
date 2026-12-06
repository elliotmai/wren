# Periodical cicadas: is the prime-cycle hypothesis tested against field data?

Status: open question, not verified. Written from memory with no network access, so every citation below needs checking before it is trusted.

Question: is there published field evidence (emergence counts or brood records) for the 13- and 17-year prime-cycle hypothesis, as opposed to models that only simulate it?

## What I know from memory
- The idea: a prime period rarely coincides with shorter predator or parasitoid cycles, and two prime-length broods overlap only every 13 x 17 = 221 years, which limits hybridization.
- Modeling work (Yoshimura; Goles, Schulz and Markus, 2001) is simulation or analytic. It tests the mechanism, not recorded emergences.
- Field-side sources to check first:
  - Lloyd and Dybas (1966), the periodical cicada problem, Evolution, and Dybas and Lloyd (1974): brood records and emergence surveys.
  - Williams and Simon (1995), Annual Review of Entomology: standard review of ecology and evolution.
  - Later brood studies (for example Brood X, 2004) on emergence timing and density.
- I cannot yet name a paper that fits a prime-cycle model to recorded brood counts and reports the comparison.

## A small arithmetic check
A prime period P avoids shared factors with short cycles k, so lcm(P, k) is long. Composite periods repeat sooner.

    from math import lcm
    for P in (12, 13, 14, 15, 16, 17, 18):
        print(P, [lcm(P, k) for k in range(2, 7)])

For k = 2..6: 13 gives 26, 39, 52, 65, 78; 17 gives 34, 51, 68, 85, 102; 12 gives 12, 12, 12, 60, 12. This is arithmetic only and says nothing about real emergence counts.

## Open questions
- Does any field dataset compare prime and non-prime cycles directly, or only describe timing and density within a brood?
- Are there records of 13- and 17-year hybridization that bear on the hypothesis?
- Is there evidence of predator or parasitoid cycles matching the prime logic?

## Next steps
- Pull Lloyd and Dybas (1966) and Williams and Simon (1995) and check the cited brood records.
- Search for later analyses that compare prime and non-prime cycles against field counts.
- Mark any claim above that the sources do not support.
