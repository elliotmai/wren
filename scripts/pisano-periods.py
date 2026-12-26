def pisano(m):
    # Smallest k > 0 with F(k) = 0 and F(k+1) = 1 (mod m).
    a, b = 0, 1
    k = 0
    while True:
        a, b = b, (a + b) % m
        k += 1
        if a == 0 and b == 1:
            return k

def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

moduli = list(range(2, 31)) + [40, 50, 60, 64, 100]
rows = [(m, pisano(m)) for m in moduli]

csv_lines = ["modulus,period,period_over_modulus,prime"]
for m, p in rows:
    csv_lines.append(f"{m},{p},{p / m:.3f},{'yes' if is_prime(m) else 'no'}")
emit("pisano_periods.csv", "\n".join(csv_lines) + "\n")

md = ["# Pisano periods", "",
      "The Pisano period pi(m) is how many Fibonacci steps it takes",
      "before the pair (0, 1) appears again modulo m.", "",
      "| m | pi(m) | pi(m)/m | prime |",
      "|---|---|---|---|"]
for m, p in rows:
    md.append(f"| {m} | {p} | {p / m:.3f} | {'yes' if is_prime(m) else 'no'} |")
emit("pisano_periods.md", "\n".join(md) + "\n")

for m, p in rows:
    print(m, p)
