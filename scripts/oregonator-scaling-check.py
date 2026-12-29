import math

# Sketch: how scaled Oregonator parameters eps and eps' depend on rate constants.
# ASSUMED forms (to compare against the draft note, not verified against it):
#   eps  = k5*A/(k3*B)
#   eps' = k4*A/(k5*B)
# Each is a monomial in the rate constants, so the log-log sensitivity
# d ln(eps)/d ln(k_i) is a constant exponent. We check it numerically.

def eps(k, A, B):
    return k["k5"] * A / (k["k3"] * B)

def eps_prime(k, A, B):
    return k["k4"] * A / (k["k5"] * B)

def sensitivity(f, k, A, B, name, h=1e-6):
    up = dict(k); up[name] *= (1 + h)
    dn = dict(k); dn[name] *= (1 - h)
    return (math.log(f(up, A, B)) - math.log(f(dn, A, B))) / (math.log(1 + h) - math.log(1 - h))

cases = [
    {"k3": 1.0, "k4": 1.0, "k5": 1.0, "A": 1.0, "B": 1.0},
    {"k3": 2.0, "k4": 0.5, "k5": 4.0, "A": 0.1, "B": 0.2},
    {"k3": 0.3, "k4": 3.0, "k5": 0.7, "A": 2.0, "B": 5.0},
]

print("case  eps          eps'        exps(eps: k3,k5)  exps(eps': k4,k5)")
for i, c in enumerate(cases, 1):
    A, B = c["A"], c["B"]
    e = eps(c, A, B)
    ep = eps_prime(c, A, B)
    s_e = (round(sensitivity(eps, c, A, B, "k3"), 6), round(sensitivity(eps, c, A, B, "k5"), 6))
    s_ep = (round(sensitivity(eps_prime, c, A, B, "k4"), 6), round(sensitivity(eps_prime, c, A, B, "k5"), 6))
    print(f"{i:<5} {e:<12.6g} {ep:<11.6g} {s_e}          {s_ep}")

print("expected exponents: eps (k3,k5) = (-1,+1); eps' (k4,k5) = (+1,-1)")
