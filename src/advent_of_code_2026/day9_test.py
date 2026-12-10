import pytest

from advent_of_code_2026.day9 import (
    find_replacement,
    parse_grid,
    repair_board_cost,
    repair_full_board_cost,
)

test_input_str = """...#..
......
F...F.
L..7..
......
...#..
"""
recovered_grid = [
    ["F", "-", "7", "#", "F", "7"],
    ['L', '.', '.', '.', '.', '.'],
    ['F', '.', '.', 'J', 'F', '.'],
    ['L', '.', '.', '7', '.', '.'],
    ['F', '.', '.', '.', '.', '.'],
    ['L', '-', 'J', '#', 'L', 'J'],
]

test_input_str2 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""

recovered_grid_2 = [
    ["F", "7", "F", "-", ".", ".", ".", ".", ".", "7"],
    ["|", "|", "|", "F", ".", ".", "|", "L", ".", "."],
    [".", ".", "|", "|", "F", "J", "L", "-", ".", "."],
    [".", ".", ".", "L", "J", "F", "-", ".", ".", "J"],
    ["L", ".", ".", "7", "#", "L", ".", ".", "-", "7"],
    ["F", ".", ".", "J", "F", "-", ".", "F", "7", "|"],
    ["|", "F", "7", "#", "L", ".", ".", "|", "|", "|"],
    ["|", "|", "|", "F", ".", ".", ".", "J", "L", "J"],
    ["|", "|", "|", "|", ".", ".", "-", "-", "-", "7"],
    ["L", "J", "L", "J", "L", "-", "-", "-", "-", "J"],
]


def test_repair_board_cost():
    grid = parse_grid(test_input_str)
    time_cost = repair_board_cost(grid)
    assert grid == recovered_grid
    assert time_cost == 290521


def test_repair_board_cost_2():
    grid2 = parse_grid(test_input_str2)
    time_cost2 = repair_board_cost(grid2)
    assert grid2 == recovered_grid_2
    assert time_cost2 == 1853455


def test_find_replacement_corner_from_two_incoming_traces():
    grid = parse_grid(".|.\n-..\n...")
    assert find_replacement((1, 1), grid) == "J"


def test_find_replacement_line_from_two_blocked_sides():
    assert find_replacement((1, 1), parse_grid("...\n#.#\n...")) == "|"
    assert find_replacement((1, 1), parse_grid(".#.\n...\n.#.")) == "-"


def test_repair_board_cost_counts_undamaged_traces():
    assert repair_board_cost(parse_grid("F-7\n|#|\nL-J")) == 50104


def test_repair_full_board_cost_example_1():
    grid = parse_grid(test_input_str)
    expected = parse_grid("F-7#F7\nL7|FJ|\nFJLJFJ\nL7F7L7\nFJ|L7|\nL-J#LJ")
    assert repair_full_board_cost(grid) == 662985
    assert grid == expected


def test_repair_full_board_cost_example_2():
    grid = parse_grid(test_input_str2)
    expected = parse_grid(
        "F7F-7F7F-7\n"
        "|||FJ||L7|\n"
        "||||FJL-J|\n"
        "|LJLJF---J\n"
        "L--7#L---7\n"
        "F--JF-7F7|\n"
        "|F7#L7||||\n"
        "|||F7|LJLJ\n"
        "|||||L---7\n"
        "LJLJL----J"
    )
    assert repair_full_board_cost(grid) == 2663193
    assert grid == expected
