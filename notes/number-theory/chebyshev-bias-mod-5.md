# Chebyshev bias mod 5 below 10^5

Status: **counts unverified.** Everything numeric here is from memory or arithmetic I have not yet checked. I will fill in the counts only after I run the small script and read its output myself.

## The question

Chebyshev noticed that primes ≡ 3 (mod 4) seemed to lead primes ≡ 1 (mod 4) for a long stretch. Mod 5 asks the same kind of question: do primes in the non-residue classes (2 and 3 mod 5) lead the residue classes (1 and 4 mod 5)?

- Quadratic residues mod 5: 1 and 4 (since 1² = 1, 2² = 4).
- Non-residues mod 5: 2 and 3.
- Primes below 10^5 are 9592 in total (recalled, unverified).
- Excluding the prime 5 itself, 9591 primes fall into the four classes 1, 2, 3, 4 mod 5.

## What I expect (unverified)

- Each class should hold roughly 9591 / 4 ≈ 2398 primes, so the differences are small and the comparison is delicate.
- My expectation, from the general Rubinstein–Sarnak picture, is that the non-residue classes 2 and 3 mod 5 lead most of the way up to 10^5, with the residue classes ahead only occasionally. I am not certain of the exact fraction of time the lead switches, and I do not want to state it as fact.

## Plan

1. Write a short standard-library script that sieves primes below 10^5 and counts each class mod 5.
2. Record the four counts and the running lead of {2,3} over {1,4} at checkpoints (for example every 10^4).
3. Compare the final counts with the estimates above, and only then replace this section's "unverified" marks with the actual numbers.

## Open questions

- At what x does the first lead change happen, if any, below 10^5?
- How many sign changes of the running difference occur below 10^5?
