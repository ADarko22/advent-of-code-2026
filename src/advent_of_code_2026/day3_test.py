import pytest

from advent_of_code_2026.day3 import part1, tree_positions, count_squares, part2

grid0 = [
    "#...#",
    ".....",
    ".....",
    ".....",
    "#...#"
]
trees_grid0 = [[0, 4], [], [], [], [0, 4]]

grid1 = [
    "#.###",
    ".##.#",
    "##.##",
    ".#.#.",
    ".##.#"
]
trees_grid1 = [[0, 2, 3, 4], [1, 2, 4], [0, 1, 3, 4], [1, 3], [1, 2, 4]]

grid2 = [
    ".##..",
    ".##.#",
    ".....",
    "#.##.",
    "..##.",
]
trees_grid2 = [[1, 2], [1, 2, 4], [], [0, 2, 3], [2, 3]]

grid3 = [
    "#####",
    "#####",
    "#####",
    "#####",
    "#####",
]
trees_grid3 = [[0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [0, 1, 2, 3, 4]]

grid4 = [
    ".#...",
    "....#",
    ".....",
    "#....",
    "...#."
]
trees_grid4 = [[1], [4], [], [0], [3]]

grid5 = ["#..#..#",
         ".......",
         ".......",
         "#..#..#",
         ".......",
         ".......",
         "#..#..#"
         ]
trees_grid5 = [[0, 3, 6], [], [], [0, 3, 6], [], [], [0, 3, 6]]

grid6 = [
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
]
trees_grid6 = [[0, 1, 2, 3, 4, 5, 6],
               [0, 1, 2, 3, 4, 5, 6],
               [0, 1, 2, 3, 4, 5, 6],
               [0, 1, 2, 3, 4, 5, 6],
               [0, 1, 2, 3, 4, 5, 6],
               [0, 1, 2, 3, 4, 5, 6],
               [0, 1, 2, 3, 4, 5, 6]
]


@pytest.mark.parametrize("grid,expected_trees", [
    (grid0, trees_grid0),
    (grid1, trees_grid1),
    (grid2, trees_grid2),
    (grid3, trees_grid3),
    (grid4, trees_grid4),
    (grid5, trees_grid5),
    (grid6, trees_grid6),
])
def test_tree_positions(grid, expected_trees: list[list[int]]):
    assert tree_positions(grid) == expected_trees


@pytest.mark.parametrize("trees,expected_squares", [
    (trees_grid0, 1),
    (trees_grid1, 1),
    (trees_grid2, 2),
    (trees_grid3, 30),
    (trees_grid4, 0),
    (trees_grid5, 5),
    (trees_grid6, 91),
])
def test_count_squares_without_rotation(trees: list[list[int]], expected_squares: int) -> None:
    assert count_squares(trees, with_rotation=False) == expected_squares


@pytest.mark.parametrize("trees,expected_squares", [
    (trees_grid0, 1),
    (trees_grid3, 50),
    (trees_grid4, 1),
    (trees_grid5, 6),
    (trees_grid6, 196),
])
def test_count_squares_with_rotation(trees: list[list[int]], expected_squares: int) -> None:
    assert count_squares(trees, with_rotation=True) == expected_squares


@pytest.mark.parametrize("grid,expected_squares", [
    (grid0, 1),
    (grid1, 1),
    (grid2, 2),
    (grid3, 30),
    (grid4, 0),
    (grid5, 5),
    (grid6, 91),
])
def test_part1(grid, expected_squares: int) -> None:
    assert part1(grid) == expected_squares


@pytest.mark.parametrize("grid,expected_squares", [
    (grid0, 1),
    (grid3, 50),
    (grid4, 1),
    (grid5, 6),
    (grid6, 196),
])
def test_part2(grid, expected_squares: int) -> None:
    assert part2(grid) == expected_squares
