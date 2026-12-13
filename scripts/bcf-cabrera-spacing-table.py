import math

# Dimensionless table: critical 2D-nucleus radius r_c in units of (Omega*gamma/kT),
# using the Gibbs-Thomson form r_c = 1/ln(1+sigma) (sigma = supersaturation).
# Candidate step spacings: 4*pi*r_c and 19*r_c, shown as multiples of r_c.
# The ratio 19/(4*pi) is independent of sigma, so the two expressions only
# differ by a constant prefactor; the table makes that visible.

sigmas = [0.001, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5]
rows = []
rows.append("sigma,r_c,4pi_r_c,19_r_c,ratio_19_over_4pi")
for s in sigmas:
    rc = 1.0 / math.log(1.0 + s)
    a = 4 * math.pi * rc
    b = 19 * rc
    rows.append("%g,%.4f,%.4f,%.4f,%.4f" % (s, rc, a, b, b / a))
out = "\n".join(rows) + "\n"
print(out)
emit("spacing_table.csv", out)
