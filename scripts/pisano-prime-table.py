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
lines.append("check: for p = 1 or 4 mod 5 the period divides p-1;")
lines.append("       for p = 2 or 3 mod 5 it divides 2(p+1);")
lines.append("       p = 5 is the special case 4p (shown as 'special')")
lines.append("")
lines.append(f"{'prime':>5} {'period':>7} {'check':>8}")
lines.append(f"{'-----':>5} {'------':>7} {'-----':>8}")
for p in primes:
    k = pisano(p)
    if p % 5 == 0:
        label = "special" if k == 4 * p else "FAIL"
    elif p % 5 in (1, 4):
        label = "ok" if (p - 1) % k == 0 else "FAIL"
    else:
        label = "ok" if (2 * (p + 1)) % k == 0 else "FAIL"
    lines.append(f"{p:>5} {k:>7} {label:>8}")
lines.append("")
lines.append(f"primes counted: {len(primes)}")

emit("pisano_table.txt", "\n".join(lines) + "\n")
print("\n".join(lines))
