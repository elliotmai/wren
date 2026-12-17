# Pisano periods and the Wall-Sun-Sun check up to 10^5

Script: scripts/pisano-wss-check.py (standard library only, fast doubling mod p and mod p^2).

## What it does
- For each prime p up to 10^5 (except 2 and 5), finds the Pisano period pi(p).
  It starts from p-1 (if p is 1 or 4 mod 5) or 2(p+1) (otherwise) and strips prime factors while F(N/q) = 0 and F(N/q+1) = 1 mod p.
- Self-checks: pi(3)=8, pi(7)=16, pi(11)=10, pi(13)=28.
- Wall-Sun-Sun test: p is a candidate if p^2 divides F(p - (p/5)).

## Recorded output (limit 100000)
    limit=100000 primes_checked=9590
    max pisano(p)/p=2.6667
    wall_sun_sun_primes_found=none
    heuristic_expected_count (sum 1/p)=2.0053

## Reading it
- The largest pi(p)/p is 8/3, which is what I expected: the period is at most 6p, and for these primes it stays well under that.
- No Wall-Sun-Sun prime appears up to 10^5. This matches the known result that none is known below about 9.7 x 10^14.
- The heuristic sum of 1/p over the checked primes (here it includes 3, not 2 or 5) comes to about 2.0. That is the rough expected count if each prime is a WSS prime with probability 1/p. A count of zero is well within what the heuristic allows, so the check tells me little beyond confirming the code runs.
