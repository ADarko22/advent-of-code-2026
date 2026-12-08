# Advent of Code - 2026

Find all the solutions to the [Advent of Code - 2026](https://adventofcode.com/2026) written in Python.

## The Good Learning Day?

### Day 3

***[Petrichor](https://en.wikipedia.org/wiki/Petrichor)** is the earthy scent released from rock or soil after dry
conditions when they are exposed to moisture.
More commonly known as the smell of rain.*

### Day 7

Part 1 made me believe this was a problem of [Topological Storting](https://en.wikipedia.org/wiki/Topological_sorting).
Building the Graph of dependencies and iteratively using Breath-First Search solved it.

Part 2 showed me the truth. This was actually a system of linear equations!
My memories went back to the first year of University to recall
the  [Gaussian_elimination](https://en.wikipedia.org/wiki/Gaussian_elimination) algorithm. Back then I was using it to
solve system of linear equations on the paper, so this was a great opportunity to experiment an implementation of the
algorithm!

### Day 8

Part 2 is another smart application of mathematics: reverting from the indices
in `[password_start, password_start+password_length]` to the corresponding index in the `seed`.

The intuition is that a given `index` can be recursively mapped back to the original `seed`:

```
Index:   0 1 2 3 4 | 5 | 6 7 | 8 9 10 | 11 12 13 14 | ...
Letter:  a b c d e | a | c b | e d c  | c  a  e  d  | ...
Block:   ---seed-- |S1 | S2  |  S3    |     S4      |
```

At the start of step `N` the original `seed` has been extended with `(N-1) * N / 2` letters, so the `index` is in
between index `len(seed) + (N-1) * N / 2` and `len(seed) + N * (N+1) / 2`. Leading to
`(N-1)^2 <= index - len(seed) < (N+1)^2`, which resolves the `N`.

Knowing how each step is constructed allows to identify the corresponding index within the block from `len(seed) + N` to
`len(seed) + 2*N`, from which the letters appended in reverse order were taken from.