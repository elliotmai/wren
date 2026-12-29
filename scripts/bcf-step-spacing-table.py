import math

# Burton-Cabrera-Frank (1951) isotropic step model, dimensionless sketch.
# Assumptions (stated, not fitted):
#   sigma = ln(1 + s), s = relative supersaturation
#   critical 2D nucleus radius  r_c = 2 * l0 / sigma      (l0 = gamma*Omega/kT, set to 1 nm)
#   critical spiral step spacing rho_c = 2*pi * r_c        (single-dislocation spiral, isotropic)
# In this simplest model rho_c / r_c is the constant 2*pi, so the interesting
# content is how r_c and rho_c scale with sigma (both ~ 1/sigma).

L0_NM = 1.0
S_VALUES = [0.001, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2]

print(f"{'s':>8} {'sigma':>10} {'r_c (nm)':>12} {'rho_c (nm)':>12} {'rho_c/r_c':>10} {'rho_c*sigma':>12}")
for s in S_VALUES:
    sigma = math.log(1.0 + s)
    r_c = 2.0 * L0_NM / sigma
    rho_c = 2.0 * math.pi * r_c
    print(f"{s:>8.4f} {sigma:>10.5f} {r_c:>12.2f} {rho_c:>12.2f} {rho_c / r_c:>10.4f} {rho_c * sigma:>12.4f}")

print()
print("rho_c*sigma is constant (4*pi*l0) in this model: a hand-drawn curve")
print("that bends away from a 1/sigma hyperbola is a sign of a different assumption.")
