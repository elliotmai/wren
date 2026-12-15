import math

# Just-intonation reference intervals (name, numerator, denominator), within one octave.
JUST = [
    ("unison", 1, 1), ("minor 3rd 6:5", 6, 5), ("major 3rd 5:4", 5, 4),
    ("perfect 4th 4:3", 4, 3), ("tritone 45:32", 45, 32), ("perfect 5th 3:2", 3, 2),
    ("minor 6th 8:5", 8, 5), ("major 6th 5:3", 5, 3), ("minor 7th 16:9", 16, 9),
    ("major 7th 15:8", 15, 8),
]

def cents(r):
    return 1200 * math.log2(r)

def reduce_octave(r):
    while r >= 2:
        r /= 2
    while r < 1:
        r *= 2
    return r

def nearest_just(r):
    c = cents(reduce_octave(r))
    best = None
    for name, n, d in JUST:
        jc = cents(n / d)
        diff = c - jc
        if best is None or abs(diff) < abs(best[2]):
            best = (name, jc, diff)
    return best

# Input lines: "label ratio", e.g. "prime 2"; stops at end of input.
notes = []
while True:
    try:
        line = input()
    except EOFError:
        break
    parts = line.split()
    if len(parts) == 2:
        notes.append((parts[0], float(parts[1])))

print("Partials (ratio to hum = 1):")
for label, r in notes:
    print(f"  {label:<12} {r:6.3f}")

print()
print("Pairwise intervals (cents, and nearest just interval within the octave):")
for i in range(len(notes)):
    for j in range(i + 1, len(notes)):
        (la, ra), (lb, rb) = notes[i], notes[j]
        c = cents(rb / ra)
        name, jc, diff = nearest_just(rb / ra)
        print(f"  {la:>8} -> {lb:<8} {c:8.1f} c   nearest {name:<16} {jc:7.1f} c   off {diff:+6.1f} c")
