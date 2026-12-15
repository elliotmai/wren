def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]

def pisano(m):
    a, b, k = 0, 1, 0
    while True:
        a, b = b, (a + b) % m
        k += 1
        if a == 0 and b == 1:
            return k

LIMIT = 3000
rows = []
for p in primes_upto(LIMIT):
    pi = pisano(p)
    r = p % 5
    if p == 2:
        ok = None
    elif r in (1, 4):
        ok = (p - 1) % pi == 0
    elif r in (2, 3):
        ok = (2 * (p + 1)) % pi == 0
    else:
        ok = None
    rows.append((p, r, pi, ok))

lines = ["p,p_mod_5,pisano,divides_expected"]
for p, r, pi, ok in rows:
    lines.append(f"{p},{r},{pi},{'' if ok is None else ok}")
emit("pisano_periods.csv", "\n".join(lines) + "\n")

print("primes checked:", len(rows))
for cls in (0, 1, 2, 3, 4):
    sub = [x for x in rows if x[1] == cls]
    if not sub:
        continue
    checked = [x for x in sub if x[3] is not None]
    good = sum(1 for x in checked if x[3])
    print(f"p mod 5 = {cls}: n={len(sub)}, expected-divisor holds {good}/{len(checked)}")
    print("   first:", [(x[0], x[2]) for x in sub[:8]])
    print("   max ratio pi/p:", round(max(x[2] / x[0] for x in sub), 3))
print("pi(2) =", pisano(2), " pi(3) =", pisano(3), " pi(5) =", pisano(5))
bad = [x for x in rows if x[3] is False]
print("exceptions:", bad[:10])
