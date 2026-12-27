# Sunflower spiral: turns per point, golden vs 3/8 packing

Each point n sits at angle n × f (in turns), where f is the packing fraction.
Columns per fraction: total turns so far (unwrapped), angle mod 1, distinct rays used so far.

```
point n | golden 0.381966: turns so far, angle mod 1, distinct rays | 3/8 = 0.375: turns so far, angle mod 1, distinct rays
      1 |    0.3820    0.3820    1 |    0.3750    0.3750    1
      2 |    0.7639    0.7639    2 |    0.7500    0.7500    2
      3 |    1.1459    0.1459    3 |    1.1250    0.1250    3
      4 |    1.5279    0.5279    4 |    1.5000    0.5000    4
      5 |    1.9098    0.9098    5 |    1.8750    0.8750    5
      6 |    2.2918    0.2918    6 |    2.2500    0.2500    6
      7 |    2.6738    0.6738    7 |    2.6250    0.6250    7
      8 |    3.0557    0.0557    8 |    3.0000    0.0000    8
      9 |    3.4377    0.4377    9 |    3.3750    0.3750    8
     10 |    3.8197    0.8197   10 |    3.7500    0.7500    8
     11 |    4.2016    0.2016   11 |    4.1250    0.1250    8
     12 |    4.5836    0.5836   12 |    4.5000    0.5000    8
     13 |    4.9656    0.9656   13 |    4.8750    0.8750    8
     14 |    5.3475    0.3475   14 |    5.2500    0.2500    8
     15 |    5.7295    0.7295   15 |    5.6250    0.6250    8
     16 |    6.1115    0.1115   16 |    6.0000    0.0000    8
```

Source: scripts/spiral-turns-table.py

Reading: the 3/8 packing repeats after 8 points (8 rays only), while the golden
fraction keeps producing new rays every point.
