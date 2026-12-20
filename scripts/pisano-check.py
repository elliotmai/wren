import math

def pisano(n):
    # Smallest k > 0 with F(k) = 0 and F(k+1) = 1 (mod n).
    if n == 1:
        return 1
    a, b = 0, 1
    for i in range(1, 6 * n + 2):
        a, b = b, (a + b) % n
        if a == 0 and b == 1:
            return i
    return None

def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(math.isqrt(p)) + 1))]

N = 60
P = {n: pisano(n) for n in range(1, N + 1)}

# Hand-checked values for n = 1..10 (standard table).
KNOWN = {1: 1, 2: 3, 3: 8, 4: 6, 5: 20, 6: 24, 7: 16, 8: 12, 9: 24, 10: 60}

checks = []
for n, v in KNOWN.items():
    checks.append((f"known pi({n}) = {v}", P[n] == v))

primes = primes_upto(N)
for p in primes:
    if p == 2 or p == 5:
        continue
    if p % 5 in (1, 4):
        checks.append((f"pi({p}) divides {p-1}", (p - 1) % P[p] == 0))
    else:
        checks.append((f"pi({p}) divides {2*(p+1)}", (2 * (p + 1)) % P[p] == 0))

for p in primes:
    k = 2
    while p ** k <= N:
        checks.append((f"pi({p}^{k}) = {p}^{k-1} * pi({p})", P[p ** k] == p ** (k - 1) * P[p]))
        k += 1

for m in range(2, N + 1):
    for n in range(m + 1, N + 1):
        if m * n > N or math.gcd(m, n) != 1:
            continue
        checks.append((f"pi({m*n}) = lcm(pi({m}), pi({n}))", P[m * n] == math.lcm(P[m], P[n])))

passed = sum(1 for _, ok in checks if ok)
failed = [d for d, ok in checks if not ok]

lines = ["# Pisano periods pi(n) for n = 1..%d" % N, "", "| n | pi(n) |", "|---|---|"]
for n in range(1, N + 1):
    lines.append(f"| {n} | {P[n]} |")
lines += ["", f"Checks run: {len(checks)}, passed: {passed}, failed: {len(failed)}"]
for d in failed:
    lines.append(f"- FAILED: {d}")
emit("pisano_table.md", "\n".join(lines) + "\n")
print(f"checks={len(checks)} passed={passed} failed={len(failed)}")
for d in failed:
    print("FAILED", d)
