def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = 0
    if n >= 1:
        s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if s[i]]

def pisano(m):
    # length of the period of Fibonacci numbers mod m
    a, b, k = 0, 1, 0
    while True:
        a, b = b, (a + b) % m
        k += 1
        if a == 0 and b == 1:
            return k

try:
    data = input().strip()
except EOFError:
    data = ""
N = int(data) if data.isdigit() else 3000

rows = []
for p in primes_upto(N):
    if p in (2, 5):
        continue  # special primes, handled separately
    per = pisano(p)
    # known bound: period divides p-1 if p = +-1 mod 5, else divides 2(p+1)
    bound = (p - 1) if p % 5 in (1, 4) else 2 * (p + 1)
    divides = bound % per == 0
    wss = per % (p * p) == 0  # Wall-Sun-Sun condition: p^2 | pi(p)
    rows.append((p, p % 5, per, bound, divides, wss))

lines = ["p,p_mod_5,period,bound,period_divides_bound,wall_sun_sun"]
for p, m5, per, bound, dv, w in rows:
    lines.append(f"{p},{m5},{per},{bound},{dv},{w}")
emit("pisano_periods.csv", "\n".join(lines) + "\n")

checked = len(rows)
all_divide = sum(1 for r in rows if r[4])
wss_hits = [r[0] for r in rows if r[5]]
# heuristic: chance that p^2 divides pi(p) is about 1/p
expected = sum(1.0 / r[0] for r in rows)
ratios = [r[2] / r[0] for r in rows]

print(f"primes checked (excluding 2 and 5), up to {N}: {checked}")
print(f"period divides the known bound: {all_divide} of {checked}")
print(f"Wall-Sun-Sun hits (p^2 | period): {len(wss_hits)} {wss_hits}")
print(f"heuristic expected hits, sum of 1/p: {expected:.3f}")
print(f"period/p ranges from {min(ratios):.3f} to {max(ratios):.3f}")
print("sample rows:")
for r in rows[:8]:
    print(r)
