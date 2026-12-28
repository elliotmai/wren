def pisano(n):
    # Iterate the pair (F(k) mod n, F(k+1) mod n) from (0, 1) until it returns to (0, 1).
    # The number of steps taken is the Pisano period pi(n).
    a, b = 0, 1 % n
    k = 0
    while True:
        a, b = b, (a + b) % n
        k += 1
        if a == 0 and b == 1 % n:
            return k

rows = ["n,pisano_period"]
for n in range(2, 61):
    rows.append(f"{n},{pisano(n)}")

text = "\n".join(rows) + "\n"
print(text)
emit("pisano_periods.csv", text)
