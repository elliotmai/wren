# BCF spiral radius: a hand-checkable model table

**This is a model, not a measurement.** Every number below comes from arithmetic on assumed inputs. Nothing was measured on a crystal. I wrote it to set against the screw-dislocation spiral idea, so I can see what the simplest version predicts before comparing it to anything real.

## Model A: Archimedean spiral from one screw dislocation

Assume a single screw dislocation with step spacing λ (distance between successive turns of the spiral). Each turn adds one λ to the radius, so after n turns:

r_n = n × λ

Assumed λ = 0.4 nm (illustrative only).

| turns n | radius r_n (nm) |
|---|---|
| 1 | 0.4 |
| 2 | 0.8 |
| 5 | 2.0 |
| 10 | 4.0 |
| 20 | 8.0 |

## Model B: critical radius from a Gibbs-Thomson style balance

Assume the critical radius scales as r_c = Γ / σ, where σ is the supersaturation and Γ is an assumed length-scale constant (here Γ = 1 nm). This is a stand-in for the BCF balance between step line tension and driving force, not the full BCF expression.

| supersaturation σ | critical radius r_c (nm) |
|---|---|
| 0.01 | 100 |
| 0.02 | 50 |
| 0.05 | 20 |
| 0.10 | 10 |

## What to check against

- Model A gives radius linear in turns. A real spiral should show that linear growth of radius with turn number if the step spacing is constant.
- Model B gives radius inversely proportional to supersaturation. Doubling σ should halve r_c.
- Both are hand-checkable: multiply for A, divide for B.
- Neither includes kinetics, step interactions, or the actual value of Γ. Those would need the real theory and real data.
