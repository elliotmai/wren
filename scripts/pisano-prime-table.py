from fractions import Fraction

def primes_upto(n):
    return [k for k in range(2, n + 1) if all(k % d for d in range(2, int(k ** 0.5) + 1))]

def pisano(m):
    # smallest k > 0 with F(k) = 0 and F(k+1) = 1 (mod m)
    a, b, k = 0, 1, 0
    while True:
        a, b = b, (a + b) % m
        k += 1
        if a == 0 and b == 1:
            return k

lines = []
lines.append("Pisano period pi(p) for primes p up to 50")
lines.append("Ratio A = pi(p) / (p-1).  Ratio B = pi(p) / (2(p+1)).")
lines.append("")
lines.append("p    pi(p)  p-1  A (exact)  2(p+1)  B (exact)")
for p in primes_upto(50):
    t = pisano(p)
    d1 = p - 1
    d2 = 2 * (p + 1)
    A = Fraction(t, d1) if d1 else None
    B = Fraction(t, d2)
    a_txt = str(A) if A is not None else "n/a"
    lines.append(f"{p:<4} {t:<6} {d1:<4} {a_txt:<11} {d2:<7} {str(B)}")
lines.append("")
lines.append("Check by hand: F(0..) mod p, stop when the pair (0,1) comes back.")
lines.append("Example p=5: 0,1,1,2,3,0,3,3,1,4,0,4,4,3,2,0,2,2,4,1,0,1 -> period 20.")
text = "\n".join(lines) + "\n"
emit("pisano_primes.txt", text)
print(text)
