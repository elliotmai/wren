# Oregonator scaling: where epsilon and epsilon-prime come from

A pencil-and-paper check of how the two small scaling parameters of the
Field-Noyes Oregonator (the model of the Belousov-Zhabotinsky reaction)
come from the rate constants k_i.

## Reactions (Field-Noyes, simplified)

- R1: A + Y -> X          rate k1 [A][Y]
- R2: X + Y -> 2P         rate k2 [X][Y]
- R3: A + X -> 2X + 2Z    rate k3 [A][X]
- R4: 2X -> P + A         rate k4 [X]^2
- R5: B + Z -> (1/2) f Y  rate k5 [B][Z]

X = HBrO2, Y = Br-, Z = oxidized catalyst, A = BrO3-, B = organic substrate.
A and B are treated as held roughly constant.

## Scaled equations

With dimensionless x, y, z and time tau = k5 B t:

    eps  dx/dtau = q y - x y + x (1 - x)
    eps' dz/dtau = x - z
          dy/dtau = -q y - x y + f z

## The two small parameters (standard convention, Tyson-style)

    eps  = k5 B / (k3 A)
    eps' = 2 k4 k5 B / (k2 k3 A)

Interpretation: eps is the ratio of the slow time scale (k5 B, the
consumption of Z) to the fast autocatalytic time scale (k3 A).
eps' adds the k4 path, which sets how fast X is removed relative to
the fast scale.

Caveat: the prefactors (the 2 in eps', and whether A or B appear in the
q definition) depend on the scaling convention. Check against the source
you are using before relying on exact numbers.

## Hand check: units

- k5 B and k3 A are both 1/s, so eps is dimensionless.
- k4 k5 B has units (1/(M s)) (1/s) = 1/(M s^2).
- k2 k3 A has units (1/(M s)) (1/s) = 1/(M s^2).
- Their ratio is dimensionless, so eps' is too.

## Worked example (illustrative numbers, not measured values)

Take k3 A = 2.0 s^-1, k5 B = 0.01 s^-1, k2 = 1.0e6 /(M s), k4 = 2.0e3 /(M s).

- eps  = 0.01 / 2.0 = 0.005
- eps' = 2 (2.0e3)(0.01) / ((1.0e6)(2.0)) = 40 / 2.0e6 = 2.0e-5

Both are small, which is what makes x fast and z slow, so the
relaxation-oscillation picture applies.
