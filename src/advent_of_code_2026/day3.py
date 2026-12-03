"""
--- Day 3: Foggy Forest ---

The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#

These maps each contain two squares:

#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.

This map contains 5 squares (four small and one large):

#.#.#
.....
#.#.#
.....
#.#.#

This map contains 30 squares:

#####
#####
#####
#####
#####

Analyze your map of all the trees in the area. How many squares does the map contain?

--- Part Two ---

As you're finishing your analysis, one of the Elves points out that the local afforestation protocols don't actually require that the trees be planted in a grid-aligned way. The resulting squares might be rotated!

Your job is once again to count squares, but now, you'll need to include squares at any rotation. For example, these maps each contain one square:

#...#
.....
.....
.....
#...#

.#...
....#
.....
#....
...#.

..#..
.....
#...#
.....
..#..

....#..
.......
#......
.......
......#
.......
..#....

These maps each contain 6 squares (four small squares, a medium square, and a large square):

#..#..#
.......
.......
#..#..#
.......
.......
#..#..#

..#....
....#..
.#....#
...#...
#....#.
..#....
....#..

This map contains 5 squares:

#.###
.##.#
##.##
.#.#.
.##.#

This map contains 196 squares:

#######
#######
#######
#######
#######
#######
#######

Analyze your map again. Allowing for rotated squares, how many squares does the map contain?
"""
from advent_of_code_2026.utils import read_day_file


def tree_positions(grid: list[str]) -> list[list[int]]:
    """
    Returns, for each row of the grid, a list of int representing the indices where a tree (#) is present
    """
    return [[idx for idx, cell_content in enumerate(row) if cell_content == "#"] for row in grid]


def _has_square_below(
        row_sets: list[set[int]],
        top_left_y: int,
        left_x: int,
        right_x: int,
        right_rotation: int = 0,
) -> bool:
    """
    Checks for the existence of a square below the given location accounting for rotations to right.

    :param top_left_y: indicates the row where left_x is.
    :param left_x: indicates the column where the top left corner is.
    :param right_x: indicates the column where the right corner is (note that the top_right_y can be down).
    :param right_rotation: indicates the rotations to right, which moves bottom left_x and right_x to down and left.
    """
    side_len = right_x - left_x
    bottom_left_y = top_left_y + side_len
    top_right_y = top_left_y + right_rotation
    bottom_right_y = top_right_y + side_len

    if bottom_left_y >= len(row_sets) or bottom_right_y >= len(row_sets):
        return False

    bottom_left_x = left_x - right_rotation
    bottom_right_x = right_x - right_rotation

    return (
        bottom_left_x in row_sets[bottom_left_y]
        and bottom_right_x in row_sets[bottom_right_y]
    )


def _iter_rotations(num_rows: int, y: int, with_rotation: bool):
    if not with_rotation:
        yield 0
        return
    yield from range(num_rows - y)


def count_squares(tree_rows: list[list[int]], with_rotation: bool) -> int:
    row_sets = [set(row) for row in tree_rows]
    num_rows = len(tree_rows)
    square_count = 0

    for y, row in enumerate(tree_rows):
        for left_x in row:
            for rotation in _iter_rotations(num_rows, y, with_rotation):
                rotated_y = y + rotation

                for right_x in tree_rows[rotated_y]:
                    if right_x > left_x and _has_square_below(row_sets, y, left_x, right_x, right_rotation=rotation):
                        square_count += 1

    return square_count


def part1(grid: list[str]) -> int:
    tree_rows = tree_positions(grid)
    return count_squares(tree_rows, with_rotation=False)


def part2(grid: list[str]) -> int:
    tree_rows = tree_positions(grid)
    return count_squares(tree_rows, with_rotation=True)


def main():
    input_str = read_day_file(3)
    grid = [row for row in input_str.splitlines()]
    print(f"Input: {len(grid)} x {len(grid[0])}")
    part1_result = part1(grid)
    print(part1_result)
    part2_result = part2(grid)
    print(part2_result)


if __name__ == "__main__":
    main()
