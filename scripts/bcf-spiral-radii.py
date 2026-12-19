raw = input().strip() if True else ""
try:
    r_c = float(raw) if raw else 10.0
except ValueError:
    r_c = 10.0
rho = 2.0 * r_c
N = 8

print("r_c = %g nm, turn spacing rho = %g nm" % (r_c, rho))
print("n, r_n (nm)")
for n in range(N):
    r_n = r_c + n * rho
    print("%d, %g" % (n, r_n))
