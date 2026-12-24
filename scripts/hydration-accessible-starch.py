"""Toy sourdough mixing model: dough hydration vs fraction of water-accessible starch.

Model (deliberately simple, checkable by hand):
  flour = 1000 g
  starch = 0.70 * flour = 700 g
  protein = 0.12 * flour = 120 g
  water bound to gluten = 1.5 g per g protein = 180 g (not free for starch)
  water needed to make starch fully accessible = 0.80 g per g starch = 560 g
  hydration H = total water / flour (g/g)

  water_total = 1000 * H
  free_water  = max(0, water_total - 180)
  accessible  = min(1, free_water / 560)

Hand check, H = 0.65: water 650, free 470, 470/560 = 0.839
"""
FLOUR = 1000.0
STARCH = 0.70 * FLOUR
PROTEIN = 0.12 * FLOUR
BOUND_PER_PROTEIN = 1.5
BOUND = BOUND_PER_PROTEIN * PROTEIN
NEED_PER_STARCH = 0.80
NEED = NEED_PER_STARCH * STARCH

rows = []
h = 0.50
while h <= 0.8501:
    water = FLOUR * h
    free = max(0.0, water - BOUND)
    acc = min(1.0, free / NEED)
    rows.append((round(h, 2), water, free, acc, acc * STARCH))
    h += 0.05

print("H    water_g  free_g  accessible  accessible_starch_g")
for r in rows:
    print(f"{r[0]:.2f}  {r[1]:7.1f}  {r[2]:6.1f}  {r[3]:10.3f}  {r[4]:18.1f}")

first_full = next((r[0] for r in rows if r[3] >= 1.0), None)
print(f"\nStarch fully accessible from H = {first_full} (model threshold {(BOUND + NEED) / FLOUR:.3f})")

csv = ["hydration,water_g,free_water_g,accessible_fraction,accessible_starch_g"]
for r in rows:
    csv.append(f"{r[0]:.2f},{r[1]:.1f},{r[2]:.1f},{r[3]:.3f},{r[4]:.1f}")
emit("hydration_table.csv", "\n".join(csv) + "\n")
