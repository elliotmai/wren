import math

def pisano(n):
    # Period of Fibonacci numbers mod n. The period always divides 6n for n >= 2.
    if n == 1:
        return 1
    a, b = 0, 1
    for i in range(1, 6 * n + 2):
        a, b = b, (a + b) % n
        if a == 0 and b == 1:
            return i
    return None

def factor(n):
    f, d = [], 2
    while d * d <= n:
        k = 0
        while n % d == 0:
            n //= d
            k += 1
        if k:
            f.append(f"{d}^{k}")
        d += 1
    if n > 1:
        f.append(str(n))
    return " * ".join(f) if f else "1"

try:
    N = int(input().strip())
except Exception:
    N = 60
N = max(2, min(N, 400))

pi = {n: pisano(n) for n in range(1, N + 1)}

# Table rows for hand checking
lines = ["n,factorization,pisano"]
for n in range(1, N + 1):
    lines.append(f"{n},{factor(n)},{pi[n]}")
emit("pisano_table.csv", "\n".join(lines) + "\n")

# Multiplicative check: for coprime m, n, pi(m*n) should equal lcm(pi(m), pi(n))
checked = 0
breaks = []
for m in range(2, N + 1):
    for n in range(m + 1, N + 1):
        if m * n > N * 4 or math.gcd(m, n) != 1:
            continue
        mn = m * n
        p_mn = pisano(mn)
        pred = pi[m] * pi[n] // math.gcd(pi[m], pi[n])
        checked += 1
        if p_mn != pred:
            breaks.append((m, n, mn, p_mn, pred))

print(f"Checked {checked} coprime pairs with m, n <= {N} (products up to {4 * N}).")
if breaks:
    print("Pattern breaks (m, n, mn, pi(mn), lcm):")
    for b in breaks:
        print(b)
else:
    print("No breaks: pi(mn) = lcm(pi(m), pi(n)) held for every coprime pair checked.")
print("Table written: pisano_table.csv (n, factorization, pi(n)) for hand checks.")
