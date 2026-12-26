def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

def pisano(n):
    # period of Fibonacci numbers mod n: count steps until the pair (0, 1) returns
    a, b = 0, 1
    k = 0
    while True:
        a, b = b, (a + b) % n
        k += 1
        if a == 0 and b == 1:
            return k

primes = [p for p in range(3, 51) if is_prime(p)]

lines = []
lines.append("Pisano periods pi(p) for primes p from 3 to 50")
lines.append("check: period must divide p-1 or 2(p+1) (known rule for primes)")
lines.append("")
lines.append(f"{'prime':>5} {'period':>7} {'check':>6}")
lines.append(f"{'-----':>5} {'------':>7} {'-----':>6}")
for p in primes:
    k = pisano(p)
    ok = ((p - 1) % k == 0) or ((2 * (p + 1)) % k == 0)
    lines.append(f"{p:>5} {k:>7} {'ok' if ok else 'FAIL':>6}")
lines.append("")
lines.append(f"primes counted: {len(primes)}")

emit("pisano_table.txt", "\n".join(lines) + "\n")
print("\n".join(lines))
