from math import gcd

def pisano(n):
    a, b, k = 0, 1, 0
    while True:
        a, b = b, (a + b) % n
        k += 1
        if a == 0 and b == 1:
            return k

def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def lcm(a, b):
    return a * b // gcd(a, b)

rows = ["n,p,q,pi_n,pi_p,pi_q,lcm_parts,product_parts,equals_lcm,equals_product"]
mismatch_lcm = 0
equal_product = 0
total = 0
for n in range(6, 201):
    f = factor(n)
    if len(f) != 2 or any(e != 1 for e in f.values()):
        continue  # only n = p*q with distinct primes
    p, q = sorted(f)
    pn, pp, pq = pisano(n), pisano(p), pisano(q)
    L = lcm(pp, pq)
    P = pp * pq
    el = pn == L
    ep = pn == P
    total += 1
    if not el:
        mismatch_lcm += 1
    if ep:
        equal_product += 1
    rows.append(f"{n},{p},{q},{pn},{pp},{pq},{L},{P},{el},{ep}")

print(f"semiprimes p*q (distinct primes) checked: {total}")
print(f"pi(pq) != lcm(pi(p), pi(q)): {mismatch_lcm}")
print(f"pi(pq) == pi(p)*pi(q) (product, not lcm): {equal_product}")
print("first 12 rows:")
for r in rows[1:13]:
    print(r)
emit("pisano_pq.csv", "\n".join(rows) + "\n")
