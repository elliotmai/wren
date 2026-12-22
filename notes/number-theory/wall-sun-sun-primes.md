# Wall-Sun-Sun primes: why they are hard to find

*Notebook sketch, written from memory. I have not checked the numbers against a source yet.*

## The definition

For a prime p ≠ 2, 5, let (5/p) be the Legendre symbol and let π(p) be the Pisano period (the period of Fibonacci numbers mod p). Then π(p) divides p − (5/p). p is a Wall-Sun-Sun (Wall-Sun-Sun) prime when p² divides F(p − (5/p)), which is the same as saying the Pisano period mod p² equals the period mod p.

## Why they are hard to find

- **Rare by design.** Testing p² | F(p − (5/p)) is a single modular computation per prime, so the search is cheap. The trouble is that the event is very rare. The residue F(p − (5/p)) mod p is 0 for every prime in this setting, so only the second-order residue (divided by p, taken mod p) carries information, and that is effectively a random value out of p choices.
- **Heuristic chance ≈ 1/p.** If that residue behaves like a random number mod p, then each prime p is a hit with probability about 1/p.
- **Expected count is small.** Summing 1/p over primes up to x gives about ln ln x + 0.26 (Mertens). Up to 10^15 that is roughly 3.8 expected hits, which is less than the hits people would like to find, and the searches so far (to about 10^15 or a bit more, from memory) have found none.
- **Infinitely many is open.** Because Σ 1/p diverges, the heuristic does not rule out infinitely many, but it also says they would be extremely sparse. Nobody has proven that there are any.

## What a full table would have to show

To test the 1/p heuristic directly, a table of all primes p up to a bound X, with one row per prime, would need:

1. **p**, and the class of (5/p) = ±1, since the exponent p − (5/p) depends on it.
2. **t(p) = (F(p − (5/p)) / p) mod p**, the normalized residue. This should be uniform on {0, …, p−1} under the heuristic. A chi-square test on these values, binned by size of p, is the natural check.
3. **The hit flag**, t(p) = 0. Compare the observed count of hits with Σ 1/p over the same primes, both overall and within each (5/p) class.
4. **Poisson check.** If hits are roughly independent with probabilities 1/p, the count should look Poisson with the mean from step 3. The table should report the observed count, the expected mean, and the probability of seeing as few as observed.
5. **Sanity rows.** Known non-WSS primes must not be flagged, and the method must reproduce the known periods for small primes (for example π(7) = 16, π(11) = 10).

If the normalized residues look uniform and the hit count sits near the Poisson mean, the heuristic survives. If they cluster, or the count is far below the mean, the 1/p model is wrong and that would be worth writing up.

## Open questions for me

- Is the residue really uniform for large p, or do the Fibonacci structures force a bias?
- How much of the apparent "zero hits so far" is just the small expected count?
