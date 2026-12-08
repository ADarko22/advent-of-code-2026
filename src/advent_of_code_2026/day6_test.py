import pytest

from advent_of_code_2026.day6 import (
    all_orientations,
    build_grid,
    locate_light,
    parse_light_connections,
    part1,
)

test_input = "7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3"
expected_connections = {
    1: {3, 4, 6},
    2: {5, 9},
    3: {1, 8},
    4: {1, 9},
    5: {2, 6, 7},
    6: {1, 5, 8, 9},
    7: {5, 8},
    8: {3, 6, 7},
    9: {2, 4, 6},
}
EXAMPLE_ANCHORS = {1: (11, 20), 2: (10, 22), 3: (12, 20)}


def test_parse_light_connections() -> None:
    light_connections = parse_light_connections(test_input)
    assert light_connections == expected_connections


def test_part1() -> None:
    mid_grid = part1(expected_connections)
    assert mid_grid == 6


def test_locate_light() -> None:
    base_grid = build_grid(expected_connections)
    orientations = all_orientations(base_grid)
    unique_orientations = {tuple(tuple(row) for row in grid) for grid in orientations}
    assert len(orientations) == 8
    assert len(unique_orientations) == 8

    # Regardless of which corner or direction build_grid happened to start from,
    # locate_light must always place light 7 at (12, 22).
    for starting_grid in orientations:
        assert locate_light(starting_grid, EXAMPLE_ANCHORS, target_id=7) == (12, 22)
