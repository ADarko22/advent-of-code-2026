from advent_of_code_2026.day9 import find_replacement, parse_grid, repair_board_cost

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
    vertical_grid = parse_grid("...\n#.#\n...")
    mixed_vertical_grid = parse_grid(".|.\n#.#\n...")
    horizontal_grid = parse_grid(".#.\n...\n.#.")
    assert find_replacement((1, 1), vertical_grid) == "|"
    assert find_replacement((1, 1), mixed_vertical_grid) == "|"
    assert find_replacement((1, 1), horizontal_grid) == "-"


def test_find_replacement_returns_none_when_ambiguous():
    grid = parse_grid(".|.\n...\n...")
    assert find_replacement((1, 1), grid) is None


def test_repair_board_cost_counts_undamaged_traces():
    grid = parse_grid("F-7\n|#|\nL-J")
    assert repair_board_cost(grid) == 50104


def test_repair_board_cost_rectangular_grid():
    grid = parse_grid("...\n...")
    assert repair_board_cost(grid) == 46069
    assert grid == [["F", "-", "7"], ["L", "-", "J"]]
