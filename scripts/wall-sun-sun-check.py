def fib_mod(n, m):
    # fast doubling: returns (F_n mod m, F_{n+1} mod m)
    if n == 0:
        return (0, 1 % m)
    a, b = fib_mod(n >> 1, m)
    c = (a * ((2 * b - a) % m)) % m
    d = (a * a + b * b) % m
    if n & 1:
        return (d, (c + d) % m)
    return (c, d)

def legendre5(p):
    r = p % 5
    if r in (1, 4):
        return 1
    if r in (2, 3):
        return -1
    return 0

def pisano(p):
    # period of Fibonacci mod p, by direct iteration
    a, b = 0, 1
    for k in range(1, 6 * p + 10):
        a, b = b, (a + b) % p
        if a == 0 and b == 1:
            return k
    return None

def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

LIMIT = 2000
rows = []
wss = []
count = 0
for p in range(7, LIMIT + 1):
    if not is_prime(p):
        continue
    count += 1
    eps = legendre5(p)
    e = p - eps
    f, _ = fib_mod(e, p * p)
    hit = (f == 0)
    if hit:
        wss.append(p)
    if p <= 200:
        rows.append((p, eps, e, pisano(p), hit))

print("p    (p/5)  e=p-(p/5)  pi(p)  p^2 | F_e ?")
for p, eps, e, pi, hit in rows:
    print(f"{p:<5d}{eps:>+4d}{e:>10d}{pi:>8d}  {'YES' if hit else 'no'}")
print()
print("primes 7..%d checked: %d" % (LIMIT, count))
print("Wall-Sun-Sun candidates found:", wss if wss else "none")
print("A search like this only rules out small p; it is no proof either way.")
