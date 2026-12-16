def pisano(n):
    # Period of Fibonacci numbers mod n: walk pairs (F_k, F_k+1) mod n
    # until the pair returns to (0, 1).
    a, b = 0, 1 % n
    k = 0
    while True:
        a, b = b, (a + b) % n
        k += 1
        if a == 0 and b == 1 % n:
            return k

# Hand-computed values to check against before trusting the loop.
known = {2: 3, 3: 8, 4: 6, 5: 20, 6: 24, 7: 16, 8: 12, 9: 24, 10: 60}

try:
    N = int(input().strip())
except Exception:
    N = 30
N = max(2, min(N, 200))

ok = all(pisano(n) == p for n, p in known.items())
print("hand-checked values 2..10 match:", ok)
print("n  period  period/n")
worst = (0, 0.0)
for n in range(1, N + 1):
    p = pisano(n)
    r = p / n
    if r > worst[1]:
        worst = (n, r)
    print(f"{n:<3}{p:<8}{r:.2f}")
print("largest period/n up to", N, "is at n =", worst[0], "with ratio", round(worst[1], 2))
print("Known bound: period(n) <= 6n, holds here:", all(pisano(n) <= 6 * n for n in range(1, N + 1)))
