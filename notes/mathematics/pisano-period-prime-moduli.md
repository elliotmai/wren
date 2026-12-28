# Pisano periods for prime moduli

Status: notebook page, written from memory. Items marked **[verify]** are not checked against a source yet.

## Setup

The Pisano period π(m) is the period of the Fibonacci sequence taken mod m. Since the pair (F_n, F_{n+1}) mod m determines everything after it, the sequence is purely periodic and π(m) is well defined.

## What I can state from memory

- π(2) = 3, π(5) = 20. The prime 5 is special because it divides the discriminant of the Fibonacci recurrence.
- For a prime p ≠ 2, 5, the Legendre symbol (5/p) equals (p/5) by quadratic reciprocity, so it depends only on p mod 5:
  - (5/p) = +1 when p ≡ ±1 (mod 5)
  - (5/p) = −1 when p ≡ ±2 (mod 5)
- The rank of apparition α(p) (the least n ≥ 1 with p | F_n) divides p − (5/p).
- The Pisano period is a multiple of α(p), and for primes the standard result is:
  - if p ≡ ±1 (mod 5), then π(p) divides p − 1;
  - if p ≡ ±2 (mod 5), then π(p) divides 2(p + 1). **[verify exact statement]**

So the residue of p mod 5 sets which of two divisibility bounds applies. Example check: p = 11 ≡ 1 (mod 5), and π(11) = 10 divides 10. p = 7 ≡ 2 (mod 5), and π(7) = 16 divides 2·8 = 16.

## Wall-Sun-Sun primes

A prime p is Wall-Sun-Sun (Fibonacci-Wieferich) if p² divides F_{p − (5/p)}. Equivalently, π(p²) = π(p). No such prime is known. Searches have ruled out all primes below a very large bound. **[verify bound and reference]**

## GAP: the Wall-Sun-Sun tests

I know the definition and the equivalent condition above. I have NOT read in print the specific computational tests that people use to search for Wall-Sun-Sun primes, nor the heuristic arguments about how rare they should be. Until I read a source, I should not state those tests here.

## Next

- Read a published source on the Wall-Sun-Sun search and its tests, then replace the gap with what it says.
- Check the π(p) divisibility statements against a source before relying on them.
