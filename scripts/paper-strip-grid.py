flours = [
    ("white bread flour", "high protein"),
    ("all-purpose flour", "middle protein"),
    ("whole wheat flour", "bran and germ kept"),
    ("rye flour", "little gluten"),
    ("spelt flour", "fragile gluten"),
]
hydr = [60, 65, 70, 75, 80, 85]

lines = []
lines.append("Paper-strip model: flour type x hydration")
lines.append("Hydration % = water grams / flour grams x 100")
lines.append("Each [ ] is one slot for one measured result. Cut one strip per flour.")
lines.append("")
head = "flour".ljust(22) + "".join(f"{h:>7}%" for h in hydr)
lines.append(head)
lines.append("-" * len(head))
for name, note in flours:
    row = name.ljust(22) + "".join("   [  ]  " for _ in hydr)
    lines.append(row + "  (" + note + ")")
lines.append("")
lines.append("What one row of the real table would have to contain:")
cols = [
    "flour_type        - name as bought",
    "protein_pct       - from the bag label, if given",
    "extraction_pct    - share of grain kept (white vs whole)",
    "flour_g           - grams weighed",
    "water_g           - grams weighed",
    "hydration_pct     - computed from flour_g and water_g",
    "result            - the one thing measured (e.g. rise height)",
    "notes             - anything seen by eye or touch",
]
lines.extend("  " + c for c in cols)
lines.append("")
lines.append("Only these variables are named. Nothing else is assumed.")
emit("paper-strip-grid.txt", "\n".join(lines) + "\n")
print("grid written")
