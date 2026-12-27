def lucas_mod(p):
    seq = [2 % p, 1 % p]
    while True:
        nxt = (seq[-1] + seq[-2]) % p
        if seq[-2:] == [2 % p, 1 % p] and len(seq) > 2:
            seq = seq[:-2]
            break
        seq.append(nxt)
        if len(seq) > 2 and seq[-2] == 2 % p and seq[-1] == 1 % p:
            seq = seq[:-2]
            break
    return seq

primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
lines = ["Lucas numbers L(n) modulo small primes", "",
         "L(0)=2, L(1)=1, L(n)=L(n-1)+L(n-2). Each row lists one full period of residues,",
         "starting at n=0. The period is where the pair (2,1) comes back.", "",
         "prime | period | residues over one period", "-" * 60]
for p in primes:
    r = lucas_mod(p)
    lines.append(f"{p:>5} | {len(r):>6} | " + " ".join(str(x) for x in r))
text = "\n".join(lines) + "\n"
emit("lucas-residues-small-primes.txt", text)
print(text)