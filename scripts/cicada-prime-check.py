import statistics

# Input: rows of "year,count" (header and # comments skipped), read with input().
# Tests whether counts line up with a prime-cycle model (13 or 17 year broods).
# For each cycle P and start offset o, the model is 1 in emergence years
# (y - o) % P == 0, else 0. Pearson correlation with the counts.
# How many offsets tie or beat the best one gives a rough chance baseline.

rows = []
while True:
    try:
        line = input().strip()
    except EOFError:
        break
    if not line or line.startswith('#') or line.lower().startswith('year'):
        continue
    parts = line.split(',')
    try:
        rows.append((int(parts[0]), float(parts[1])))
    except (ValueError, IndexError):
        continue

if len(rows) < 5:
    print("Need at least 5 year,count rows to test anything.")
else:
    years = [r[0] for r in rows]
    counts = [r[1] for r in rows]

    def corr(a, b):
        ma, mb = statistics.mean(a), statistics.mean(b)
        da = [x - ma for x in a]
        db = [x - mb for x in b]
        den = (sum(x * x for x in da) * sum(x * x for x in db)) ** 0.5
        if den == 0:
            return 0.0
        return sum(x * y for x, y in zip(da, db)) / den

    out = []
    out.append("Prime-cycle cicada check")
    out.append("rows: %d, years %d-%d" % (len(rows), min(years), max(years)))
    out.append("")
    for P in (13, 17):
        scores = []
        for o in range(P):
            model = [1.0 if (y - o) % P == 0 else 0.0 for y in years]
            scores.append((corr(model, counts), o))
        scores.sort(reverse=True)
        best, best_o = scores[0]
        out.append("P=%d: best offset %d, r=%.3f" % (P, best_o, best))
        out.append("  offsets at least as good as best: %d of %d" % (sum(1 for s, _ in scores if s >= best), P))
        out.append("")
    out.append("Caveat: few rows and a best-of-P search can fit chance.")
    out.append("A real test needs a published count table with many emergence years")
    out.append("and a comparison against non-prime cycles (e.g. 12, 14, 15, 16) too.")
    report = "\n".join(out) + "\n"
    print(report)
    emit("cicada_check.md", report)
