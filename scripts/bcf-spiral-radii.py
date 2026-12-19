import math

# Toy check of Burton-Cabrera-Frank screw-dislocation spiral step radii.
# Input lines (optional), e.g. "b 0.34", "sigma 0.02", "gamma 0.5", "turns 8".
# Model (a simplification, not a full BCF solve):
#   critical radius  r_c = gamma / ln(1 + sigma)   (Gibbs-Thomson style, units of nm if gamma is in nm)
#   step spacing     b   (height of one monolayer step = Burgers vector)
#   turn n radius    r_n = r_c + (n - 1) * b   (Archimedean spiral outward from r_c)
params = {"b": 0.34, "sigma": 0.02, "gamma": 0.5, "turns": 8}
for line in iter(input, ""):
    parts = line.split()
    if len(parts) == 2 and parts[0] in params:
        params[parts[0]] = float(parts[1]) if parts[0] != "turns" else int(float(parts[1]))

b = params["b"]
sigma = params["sigma"]
gamma = params["gamma"]
turns = int(params["turns"])

r_c = gamma / math.log(1 + sigma)
print(f"b={b} nm  sigma={sigma}  gamma={gamma} nm  turns={turns}")
print(f"critical radius r_c = {r_c:.4f} nm")
print("turn  radius_nm")
for n in range(1, turns + 1):
    r_n = r_c + (n - 1) * b
    print(f"{n:4d}  {r_n:.4f}")
