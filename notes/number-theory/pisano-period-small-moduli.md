# Pisano periods for small moduli (2, 3, 5)

The Pisano period π(m) is the length of the repeat of the Fibonacci sequence taken mod m. Fibonacci mod m is periodic because each term depends only on the two before it, and there are only finitely many pairs (F_n mod m, F_{n+1} mod m). The sequence starts at the pair (0, 1), so the period is the first n > 0 where the pair returns to (0, 1).

Everything below I checked by hand from F_0 = 0, F_1 = 1, F_{n+2} = F_{n+1} + F_n.

## m = 2

F mod 2: 0, 1, 1, 0, 1, 1, 0, ...

The pair (0, 1) first returns at n = 3. Period π(2) = 3.

## m = 3

F mod 3: 0, 1, 1, 2, 0, 2, 2, 1, 0, 1, ...

Pairs (F_n, F_{n+1}) mod 3 for n = 0 to 8: (0,1), (1,1), (1,2), (2,0), (0,2), (2,2), (2,1), (1,0), (0,1). The first repeat of (0,1) is at n = 8. Period π(3) = 8.

## m = 5

F mod 5: 0, 1, 1, 2, 3, 0, 3, 3, 1, 4, 0, 4, 4, 3, 2, 0, 2, 2, 4, 1, 0, 1, ...

Terms that are 0 mod 5 occur at n = 0, 5, 10, 15, 20. The term after each is 1 only at n = 0 and n = 20 (the others are 3, 4, 2). So the pair (0, 1) first returns at n = 20. Period π(5) = 20.

## Notes on what this page does not cover

- Only m = 2, 3, 5 are worked out here. Longer periods (m = 4, 6, 7, 8, ...) are left blank until I have a full source to check against.
- I have not verified any general formula or bound for π(m) on this page.
