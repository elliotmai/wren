# Lorenz number of a clean metal, about 4 K to 20 K

Status: UNVERIFIED. Written from memory of standard transport theory. No measured curve has been checked yet. Treat every number here as a prediction to test.

## Definition

L = κ / (σT), where κ is thermal conductivity, σ is electrical conductivity, and T is temperature.

The Sommerfeld value is L0 = (π²/3)(k_B/e)² ≈ 2.44 × 10⁻⁸ W·Ω/K².

## Electron term

- Heat and charge in a metal are mostly carried by the same electrons, so κ_e ≈ L0·σ·T when the electrons scatter elastically (off impurities and boundaries).
- In a clean metal at these temperatures, σ is set by impurity or boundary scattering and is nearly T-independent, so L_e should sit close to L0 and stay flat across 4 K to 20 K.
- Inelastic electron-phonon scattering breaks the elastic assumption. Its effect is usually to push L below L0, and it grows as phonons thermalize with the electrons. I expect this to matter more as T rises toward a fraction of the Debye temperature.

## Phonon term

- Phonons add a separate channel: κ = κ_e + κ_ph, so the measured L = L_e + κ_ph/(σT).
- Below about 10 K in a very pure crystal, κ_ph can rise steeply (roughly T³ while boundary-limited) and then peak as umklapp scattering takes over. Its size depends strongly on sample purity and grain size.
- Since σ is large in a clean sample, κ_ph/(σT) is small for dirty samples and can become a visible fraction for very pure ones.

## Where the crossover should sit (guess)

- Electron-dominated, L close to L0: lowest temperatures, roughly 4 K to 8 K, for a clean metal.
- Phonon contribution starts to lift L above the electron-only value: somewhere near 10 K to 20 K for very pure samples. Lower for a sample with a low Debye temperature, higher for a stiff one.
- Inelastic suppression pulls L down from L0 at the upper end, depending on the metal.

The exact crossover depends on the metal's Debye temperature, residual resistivity ratio, and grain size. I have not fixed these for any particular element.

## How to check

- Find measured κ(T) and σ(T) for a high-purity metal (copper, aluminum, or tungsten are common reference cases) with a low residual resistivity ratio, then compute L(T) = κ/(σT) point by point.
- Compare against L0 at low T, and see where L departs from it and in which direction.
- Record the sample's RRR and Debye temperature next to any curve, since both move the answer.
