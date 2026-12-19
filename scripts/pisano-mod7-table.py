def fib_mod(m, count):
    seq = [0, 1]
    for _ in range(2, count):
        seq.append((seq[-1] + seq[-2]) % m)
    return seq[:count]

def pisano_period(seq):
    # The period starts where the pair (0, 1) appears again.
    for k in range(1, len(seq) - 1):
        if seq[k] == 0 and seq[k + 1] == 1:
            return k
    return None

m = 7
count = 300
seq = fib_mod(m, count)
period = pisano_period(seq)

lines = []
lines.append("Fibonacci numbers mod %d, first %d terms" % (m, count))
lines.append("index: value (rows of 10)")
for start in range(0, count, 10):
    chunk = seq[start:start + 10]
    lines.append("%4d: %s" % (start, " ".join(str(v) for v in chunk)))
lines.append("")
lines.append("Pisano period pi(%d) found in table: %s" % (m, period))
lines.append("Check: F(period) mod m = %d, F(period+1) mod m = %d" % (seq[period], seq[period + 1]))
print("\n".join(lines))
