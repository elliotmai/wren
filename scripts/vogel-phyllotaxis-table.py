import math

phi = (1 + math.sqrt(5)) / 2
golden = 360 * (1 - 1 / phi)
print("divergence 137.5 deg vs golden angle")
print("golden angle (deg): %.10f" % golden)
print("difference (deg):   %.10f" % (golden - 137.5))
print("n  fib(n)  fib(n)/fib(n-1)  |ratio - phi|")
a, b = 1, 1
for n in range(2, 12):
    r = b / a
    print("%-2d %-7d %-15.6f %.6f" % (n, b, r, abs(r - phi)))
    a, b = b, a + b
print("drift after 100 turns (deg): %.6f" % (100 * (golden - 137.5)))
