import json

# Simple model: a cicada brood emerges in years divisible by its period T.
# A predator (or parasite) with period p and phase ph peaks in years y with (y - ph) % p == 0.
# A collision is a year where both happen. We average over all phases ph of each predator.
N = 1200  # years in the window

def collisions(T, p, ph):
    return sum(1 for y in range(1, N + 1) if y % T == 0 and (y - ph) % p == 0)

periods = list(range(2, 13))  # predator periods shorter than the brood periods
rows = []
for T in range(12, 19):
    per_pred = []
    for p in periods:
        total = sum(collisions(T, p, ph) for ph in range(p))
        per_pred.append(total / p)  # mean over phases
    mean = sum(per_pred) / len(per_pred)
    worst = max(per_pred)
    rows.append((T, mean, worst, "prime" if T in (13, 17) else ""))

lines = []
lines.append("Brood period T vs predator periods 2..12 (window %d years)" % N)
lines.append("T   mean_collisions  worst_predator  note")
for T, mean, worst, note in rows:
    lines.append("%-3d %-16.2f %-15.2f %s" % (T, mean, worst, note))
lines.append("")
lines.append("Mean collisions per predator: lower means fewer overlaps.")
text = "\n".join(lines) + "\n"
emit("collisions.txt", text)
print(text)
