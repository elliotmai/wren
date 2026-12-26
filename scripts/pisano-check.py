def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

def pisano(m):
    a, b = 0, 1
    k = 0
    while True:
        a, b = b, (a + b) % m
        k += 1
        if a == 0 and b == 1:
            return k

lines = []
lines.append("Pisano period pi(p) for primes p, checked against the known pattern")
lines.append("Rule: pi(p) divides p-1 if p = +-1 mod 5; divides 2(p+1) if p = +-2 mod 5.")
lines.append("Exception: p = 5 has pi(5) = 20 (5 divides the discriminant).")
lines.append("")
header = "%5s %6s %8s %16s %8s" % ("p", "p mod 5", "pi(p)", "pattern bound", "result")
lines.append(header)
lines.append("-" * len(header))

ok = 0
fail = 0
exc = 0
for p in range(2, 120):
    if not is_prime(p):
        continue
    r = p % 5
    k = pisano(p)
    if p == 5:
        bound = "none (exception)"
        result = "EXC"
        exc += 1
    elif r in (1, 4):
        bound = "p-1 = %d" % (p - 1)
        result = "OK" if (p - 1) % k == 0 else "FAIL"
    else:
        bound = "2(p+1) = %d" % (2 * (p + 1))
        result = "OK" if (2 * (p + 1)) % k == 0 else "FAIL"
    if result == "OK":
        ok += 1
    elif result == "FAIL":
        fail += 1
    lines.append("%5d %6d %8d %16s %8s" % (p, r, k, bound, result))

lines.append("")
lines.append("primes checked: %d, OK: %d, FAIL: %d, exceptions: %d" % (ok + fail + exc, ok, fail, exc))
text = "\n".join(lines) + "\n"
emit("pisano_check.txt", text)
print(text)
