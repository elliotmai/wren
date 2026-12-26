from fractions import Fraction

def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]

def pisano(m):
    a, b = 0, 1
    k = 0
    while True:
        a, b = b, (a + b) % m
        k += 1
        if a == 0 and b == 1:
            return k

def fmt(fr):
    return f"{fr.numerator}/{fr.denominator}" if fr.denominator != 1 else str(fr.numerator)

limit = 50
lines = []
lines.append("Pisano periods pi(p) for primes p <= %d" % limit)
lines.append("ratio1 = pi(p)/(p-1), ratio2 = pi(p)/(2(p+1))")
lines.append("")
header = f"{'p':>4} {'pi(p)':>7} {'p-1':>5} {'2(p+1)':>7} {'ratio1':>9} {'ratio2':>9}"
lines.append(header)
lines.append("-" * len(header))
for p in primes_upto(limit):
    per = pisano(p)
    r1 = Fraction(per, p - 1)
    r2 = Fraction(per, 2 * (p + 1))
    lines.append(f"{p:>4} {per:>7} {p-1:>5} {2*(p+1):>7} {fmt(r1):>9} {fmt(r2):>9}")
text = "\n".join(lines) + "\n"
emit("pisano_prime_ratio_table.txt", text)
print(text)
