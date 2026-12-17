def fib2(n, m):
    # returns (F(n) mod m, F(n+1) mod m) by fast doubling
    a, b = 0, 1
    for bit in bin(n)[2:]:
        c = a * ((2 * b - a) % m) % m
        d = (a * a + b * b) % m
        if bit == '1':
            a, b = d, (c + d) % m
        else:
            a, b = c, d
    return a, b

def prime_factors(n):
    fs, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            fs.add(d)
            n //= d
        d += 1
    if n > 1:
        fs.add(n)
    return fs

def pisano_prime(p):
    # period of Fibonacci mod prime p (p not 2 or 5)
    leg = 1 if p % 5 in (1, 4) else -1
    N = p - 1 if leg == 1 else 2 * (p + 1)
    for q in prime_factors(N):
        while N % q == 0:
            f, g = fib2(N // q, p)
            if f == 0 and g == 1:
                N //= q
            else:
                break
    return N

def sieve(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b'\x00\x00'
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]

def main():
    raw = input().strip()
    limit = int(raw) if raw.isdigit() else 100000
    # self-checks against known periods
    assert pisano_prime(7) == 16 and pisano_prime(11) == 10
    assert pisano_prime(13) == 28 and pisano_prime(3) == 8
    checked = 0
    ratio_max = 0.0
    wss = []
    heur = 0.0
    for p in sieve(limit):
        if p in (2, 5):
            continue
        checked += 1
        pi = pisano_prime(p)
        ratio_max = max(ratio_max, pi / p)
        leg = 1 if p % 5 in (1, 4) else -1
        # Wall-Sun-Sun test: p^2 divides F(p - (p/5))
        f, _ = fib2(p - leg, p * p)
        if f == 0:
            wss.append(p)
        heur += 1.0 / p
    print(f"limit={limit} primes_checked={checked}")
    print(f"max pisano(p)/p={ratio_max:.4f}")
    print(f"wall_sun_sun_primes_found={wss if wss else 'none'}")
    print(f"heuristic_expected_count (sum 1/p)={heur:.4f}")

main()
