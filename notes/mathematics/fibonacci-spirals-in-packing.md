# Why sunflower and pinecone spirals come in Fibonacci pairs

A notebook page, built from the packing idea itself.

## The setup

Place seeds one at a time. Seed k sits at radius proportional to sqrt(k) and at angle k * alpha, where alpha is the divergence angle. Each new seed is turned a fixed amount from the last one.

If alpha were 360/2 = 180 degrees, seeds would alternate sides and form two rays. If alpha were 360/3 = 120 degrees, seeds would form three rays. Any rational fraction of a turn makes a finite set of rays, with gaps between them that stay large as the head grows. That is bad packing.

The best alpha is the one that avoids rays altogether. The golden angle is

alpha = 360 / phi^2 ≈ 137.508 degrees,

where phi = (1 + sqrt 5) / 2 ≈ 1.618. Its fraction of a turn is 1/phi^2 ≈ 0.381966.

## What the angle does to the visible spirals

Look at seeds k and k + m. They differ in angle by m * alpha. If m * (1/phi^2) is very close to a whole number, seeds k and k + m sit almost on the same ray, and the chain of seeds with step m reads as a spiral. Those are the parastichies.

For m = F_n (a Fibonacci number), F_n / phi^2 is close to an integer, with error about phi^(-n). So steps of F_n seeds line up into one family of spirals. The step F_(n+1) lines up into a second family, turning the other way. Those two families cross, and the number of spirals you can count in each direction is F_n and F_(n+1).

Fibonacci numbers do this better than any other counts. A step of m seeds has error roughly |m/phi^2 - nearest integer|. That error is small only for special m, and Fibonacci numbers are the best of them.

## Why the neighbouring pair

The two counts of crossing spirals are consecutive Fibonacci numbers: 21 and 34, 34 and 55, 55 and 89 in large heads, and 8 and 13 in small ones. The ratio of the two counts sets how the lattice is tilted. Consecutive Fibonacci numbers give the most even tilt, so neither family of spirals dominates.

Non-neighbouring pairs such as 21 and 55 give the same kind of lattice, but with a sharper tilt and more visible gaps. Nature picks the pair with the tightest packing.

## Why consecutive ratios approximate phi best

The ratio F_(n+1) / F_n is a convergent of phi. The continued fraction of phi is [1; 1, 1, 1, ...], all ones, which is the slowest possible continued fraction to converge. Convergents of that kind give the best rational approximations for their size of denominator.

Concretely, |phi - F_(n+1)/F_n| is about 1 / (sqrt(5) * F_n^2). No rational with denominator F_n does better, and phi is the hardest irrational to approximate by fractions. So F_(n+1)/F_n is the best available.

The same fact explains the packing: the number that is hardest to approximate by fractions is the angle that never lines up into rays.

## Status

Open question for later: how the counts change when seeds are not equally sized, as in real heads where the packing grows outward.
