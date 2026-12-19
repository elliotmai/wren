import random

# Toy model: periodical cicadas emerge every L years. Predators peak every q years.
# A "coincidence" is a year when both occur. Hypothesis: prime L gives fewer
# coincidences with predators than composite L, and the gap depends on whether
# L shares a factor with q (gcd > 1) or not.

random.seed(7)

def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))

LENGTHS = list(range(2, 21))
PREDATORS = list(range(2, 13))
HORIZON = 1000
TRIALS = 5

def coincidence_rate(L, q):
    total = 0
    for _ in range(TRIALS):
        a = random.randrange(L)
        b = random.randrange(q)
        hits = sum(1 for t in range(HORIZON) if (t - a) % L == 0 and (t - b) % q == 0)
        total += hits
    return total / (TRIALS * HORIZON)

primes = [L for L in LENGTHS if is_prime(L)]
composites = [L for L in LENGTHS if not is_prime(L) and L > 1]

print("Baseline: chance a uniform draw from 2..20 is prime =", round(len(primes) / len(LENGTHS), 3))
print("Primes:", primes)
print()

rows = []
print("q  prime_rate  comp_rate  advantage")
for q in PREDATORS:
    pr = [coincidence_rate(L, q) for L in primes]
    cr = [coincidence_rate(L, q) for L in composites]
    p_mean = sum(pr) / len(pr)
    c_mean = sum(cr) / len(cr)
    adv = c_mean - p_mean
    rows.append((q, round(p_mean, 5), round(c_mean, 5), round(adv, 5)))
    print(q, round(p_mean, 5), round(c_mean, 5), round(adv, 5))

even = [r for r in rows if r[0] % 2 == 0]
odd = [r for r in rows if r[0] % 2 == 1]
print()
print("Mean advantage, even predator periods:", round(sum(r[3] for r in even) / len(even), 5))
print("Mean advantage, odd predator periods: ", round(sum(r[3] for r in odd) / len(odd), 5))

lines = ["q,prime_rate,composite_rate,advantage"] + [",".join(map(str, r)) for r in rows]
emit("prime_overlap_table.csv", "\n".join(lines) + "\n")
