import pytest

from advent_of_code_2026.day10 import parse_regions, Pos, instructions_in_region, part1, \
    bfs_broadcast_robots_to_shelters, part2, bfs_to_shelters

test_input = """
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""

test_regions = [
    ["###################",
     "#@#...#@....#@....#",
     "#.#.#.#.###.#.#####",
     "#...#.#.#.#.#.#...#",
     "#.#####.#.#.#.#.#.#",
     "#....S#...#S#...#S#",
     "###################"],
    ["#########################",
     "#@..#.#@....#@..#.#@....#",
     "#.###.#.#####.#.#.#####.#",
     "#.....#.#...#.#.#.#.#...#",
     "#####.#.#.###.###.#.#.###",
     "#....S#....S#....S#....S#",
     "#########################"],
    ["#########################",
     "#@..#...#@....#.#@......#",
     "#.#.#.#.#.#####.#.#.#####",
     "#.#...#.#.#.....#.#.....#",
     "#.#######.#.###.#.#####.#",
     "#...#...#.#...#.#.#...#.#",
     "#.#.#.###.###.#.#.###.#.#",
     "#.#....S#.....#S#...#..S#",
     "#########################"]
]


def test_parse_grids():
    grids = parse_regions(test_input)
    assert grids == test_regions



@pytest.mark.parametrize(
    "robot_pos,region, expected_cost", [
        ((1, 1), test_regions[0], 8),
        ((1, 7), test_regions[0], 8),
        ((1, 13), test_regions[0], 12),
    ]
)
def test_bfs_to_shelters(robot_pos: Pos, region: list[str], expected_cost: int) -> None:
    to_shelters_distances = bfs_to_shelters(region)
    assert to_shelters_distances[robot_pos] == expected_cost


@pytest.mark.parametrize(
    "region, expected_cost", [
        (test_regions[0], 28),
        (test_regions[1], 36),
        (test_regions[2], 48),
    ]
)
def test_instructions_in_region(region: list[str], expected_cost: int) -> None:
    region_instructions = instructions_in_region(region)
    assert region_instructions == expected_cost


def test_part1():
    assert part1(test_regions) == 48384


@pytest.mark.parametrize(
    "region, expected_path_len", [
        (test_regions[0], 21),
        (test_regions[1], 16),
        (test_regions[2], 34),
    ]
)
def test_bfs_broadcast_robots_to_shelters(region: list[str], expected_path_len: int) -> None:
    assert bfs_broadcast_robots_to_shelters(region) == expected_path_len


def test_part2():
    assert part2(test_regions) == 21 * 16 * 34
