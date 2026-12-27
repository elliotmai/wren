def pisano(m):
    if m == 1:
        return 1
    a, b = 0, 1
    for i in range(1, 6 * m + 2):
        a, b = b, (a + b) % m
        if a == 0 and b == 1:
            return i
    return None

lines = ["m\tpisano(m)\t6m\tpisano/6m\tpisano/m"]
for m in range(1, 31):
    p = pisano(m)
    lines.append(f"{m}\t{p}\t{6*m}\t{p/(6*m):.3f}\t{p/m:.3f}")
out = "\n".join(lines) + "\n"
emit("pisano_table.txt", out)
print(out)
