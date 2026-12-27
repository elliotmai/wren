# Periodical cicada cycles: where 13 and 17 line up

Numbers only. Two prime cycles: 13 years and 17 years.

Facts used:
- gcd(13, 17) = 1, so the cycles share no factor.
- lcm(13, 17) = 13 * 17 = 221.
- So the two broods only emerge in the same year every 221 years.

Table: the 13-year brood emerges in year 13k. Column "13k mod 17" shows how far
that year sits from the nearest 17-year emergence (0 means they coincide).

```
k    year (13k)   13k mod 17   coincide?
---  ----------   ----------   ---------
1         13          13          no
2         26           9          no
3         39           5          no
4         52           1          no
5         65          14          no
6         78          10          no
7         91           6          no
8        104           2          no
9        117          15          no
10       130          11          no
11       143           7          no
12       156           3          no
13       169          16          no
14       182          12          no
15       195           8          no
16       208           4          no
17       221           0          YES
```

Reading the table:
- The residues 13k mod 17 hit every value from 1 to 16 before returning to 0.
  That is why the 13-year brood never lands on a 17-year emergence year
  until k = 17.
- The first coincidence after year 0 is year 221.
- Within any 17-year window the 13-year brood's position shifts by 13 steps,
  so the overlap pattern drifts rather than repeating early.

Caveats:
- This is pure arithmetic on the cycle lengths. Real broods drift in timing
  and are not perfectly locked to 13 or 17 years.
- A common explanation for prime-number cycles is that they minimize how often
  predators can sync with the cicadas. That is a hypothesis I have read about,
  not something this table shows.
