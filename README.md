# Advent of Code - 2026

Find all the solutions to the [Advent of Code - 2026](https://adventofcode.com/2026) written in Python.

## The Good Learning Day?

### Day 3

***[Petrichor](https://en.wikipedia.org/wiki/Petrichor)** is the earthy scent released from rock or soil after dry
conditions when they are exposed to moisture.
More commonly known as the smell of rain.*

### Day 6

Part 1 remembered me of the approach in solving jigsaw puzzles. The intuition is to start from a corner light and build
the grid row by row.

Part 2 is a good reminder of geometry and matrix transformations. The solution is all about trying out the 8 possible
transformations (4 rotations of 90 degree + 4 rotations on the horizontally flipped grid).
Once found the transformation in which the 3 given lights have the same offset from their final positions, then
it's simply a matter of translating each light by that offset!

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

### Day 9

Day 9 challenge was in finding the logic for determining the trace based on the surrounding tiles. It required to
consider two eligibility criteria:

1. *Forced candidate*: based on the "boundaries" of the grid and the surrounding tiles
2. *Optional candidate*: includes also non-forced choices, i.e. damaged tiles (undetermined)

Part 2 is a brilliant application of [Disjoint Set](https://en.wikipedia.org/wiki/Disjoint-set_data_structure). The
constraint of building a single loop from the connected traces, means that the *optional candidate* should not connect
to the same connected component, unless it is closing the single loop.

### Day 10

Day 10 was insightful for discovering the existence of
the [A\* Search Algorithm](https://en.wikipedia.org/wiki/A*_search_algorithm) for finding efficiently the minimum cost
path to a specified target. It uses an estimate of the path cost in order to choose the path to extend.

The estimate used is `f(n) = g(n) + h(n)`, where `n` is the next node on the path, `g(n)` is the cost of the
path, and `h(n)` is a heuristic function that estimates the cost of the cheapest path from `n` to the target node.

The heuristic is problem-specific, and it is used together with a PriorityQueue.

For solving part 2, a good heuristic is the `max` distance among the robots to reach their shelter. To speed up the
computation a lookup table can be computed to find the distance from each position in the region to its shelter.

### Day 11

The challenge and the most learning on Day 11 comes from scaling the part 2.
Instead of managing the state of individual results, it requires managing interval of results, clipping and merging them
based on the conditional logic.