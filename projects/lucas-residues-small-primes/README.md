# Lucas residues modulo small primes

A short table of the Lucas numbers L(n) reduced modulo each prime up to 31.
L(0)=2, L(1)=1, and L(n)=L(n-1)+L(n-2). Each row gives the period (the length
until the pair (2,1) returns) and the residues over one full period.

- Data: `lucas-residues-small-primes.txt`
- Generator: `scripts/lucas-residues-small-primes.py`

Checks by hand: mod 3 has period 8, mod 5 has period 4, mod 7 has period 16,
mod 11 has period 10. These match the known Pisano periods for those primes.
