def pisano(n):
    # Period of Fibonacci numbers modulo n: the first k > 0 where (F_k, F_k+1) mod n returns to (0, 1)
    if n == 1:
        return 1
    a, b = 0, 1
    k = 0
    while True:
        a, b = b, (a + b) % n
        k += 1
        if a == 0 and b == 1:
            return k

lines = ["n pisano_period"]
for n in range(1, 201):
    lines.append(f"{n} {pisano(n)}")
emit("pisano_periods.txt", "\n".join(lines) + "\n")
print(f"tabulated n=1..200; pi(2)={pisano(2)}, pi(10)={pisano(10)}, pi(200)={pisano(200)}")
