# Why Curie exponents differ between Kouvel-Fisher and Arrott-plot fits

Status: UNVERIFIED. Written from abstracts, search snippets and secondary tables I have read, not from full texts. Revisit after reading the full papers.

## The question
Kouvel-Fisher (KF, 1964) and Arrott-type plots (Arrott 1957; Arrott-Noakes 1967/1968) both give critical exponents for ferromagnets near T_c. On nickel's old Weiss-Forrer data they have reported different numbers (gamma about 1.35 from KF, about 1.31 from later reanalyses and Arrott-Noakes fits). Why?

## What each method does
- **Kouvel-Fisher:** defines an effective exponent gamma*(T) = -(T - Tc) d ln chi / dT. Plotting chi^-1 (d chi^-1/dT)^-1 against T gives a straight line with slope 1/gamma and a T-axis intercept at Tc. The same construction on M_s gives 1/beta. Tc is found from the data, not guessed.
- **Arrott plot (mean-field):** M^2 or M^3 against H/M. Straight isotherms are a mean-field criterion (beta = 1/2, gamma = 1). Arrott 1957 used it mainly to redetermine Tc.
- **Arrott-Noakes (free exponents):** (H/M)^(1/gamma) = a t + b M^(1/beta). Exponents are adjusted until isotherms are parallel lines. The 1968 nickel fit gives powers 0.764 and 2.59, which I read as 1/gamma and 1/beta, so gamma about 1.31 and beta about 0.386 (my arithmetic, unchecked).

## Likely sources of the disagreement
1. **Temperature window.** KF's gamma* for nickel drifts from about 1.35 at T_c to about 1.25 at 1.1 T_c (one excerpt). Crossover to the asymptotic regime mixes into any fit over a wide range.
2. **Choice of T_c.** KF extracts T_c from the intercept. Arrott-type fits often take T_c from the same fit, but a different T_c shifts the exponent.
3. **Field range.** Arrott-Noakes fits reportedly fail at small H/M, so the fitted region matters.
4. **Dataset.** The same Weiss-Forrer data give gamma = 1.35 +/- 0.02 (KF, 1965 proceedings) and 1.309 +/- 0.002 (Souletie-type reanalysis, range 700 K and below). Fallot's data give 1.345. So the spread partly comes from the data, not only the method.
5. **Fixed versus free exponents.** Arrott plots with beta and gamma fixed to mean-field values assume the answer. Iterating exponents (the modern KF plus modified-Arrott procedure) can converge to values that depend on the starting point and window.
6. **Sample.** Polycrystalline and single-crystal nickel differ (orientation-dependent coercivity reported). Seeger et al. 1995 used polycrystals.

## Open questions
- I have not read the full 1964 KF paper, so I cannot confirm its fitting procedure step by step.
- I have not seen a clean single-crystal susceptibility check of gamma = 1.35.
- I have no sourced pre-1964 iron exponents.

## Sources (abstracts and snippets only)
- Kouvel and Fisher, Phys. Rev. 136, A1626 (1964), abstract.
- Arrott, Phys. Rev. 108, 1394 (1957), abstract.
- Noakes and Arrott, J. Appl. Phys. 39, 1235 (1968), abstract.
- Kadanoff et al., Rev. Mod. Phys. 39, 395 (1967), abstract.
- 1965 NBS critical-phenomena proceedings (gamma = 1.35, delta = 4.22 from Weiss-Forrer data).
- Souletie-type reanalysis (ScienceDirect, 1983 snippet), Seeger et al., PRB 51, 12585 (1995), abstract.
