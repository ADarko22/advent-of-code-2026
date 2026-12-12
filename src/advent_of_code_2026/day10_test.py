import pytest

from advent_of_code_2026.day10 import parse_regions, bfs_robot_to_shelters, Pos, place_all_robots_in_region, part1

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
    "robot_pos,region, expected_path", [
        ((1, 1), test_regions[0], "DDDDRRRR"),
        ((1, 7), test_regions[0], "RRRRDDDD"),
        ((1, 13), test_regions[0], "DDDDRRUURRDD"),
    ]
)
def test_bfs_robot_to_shelters(robot_pos: Pos, region: list[str], expected_path:str) -> None:
    robot_shelter_cost_list = bfs_robot_to_shelters(region, robot_pos)
    assert robot_shelter_cost_list == expected_path


@pytest.mark.parametrize(
    "region, expected_cost", [
        (test_regions[0], 28),
        (test_regions[1], 36),
        (test_regions[2], 48),
    ]
)
def test_place_all_robots_in_region(region: list[str], expected_cost: int) -> None:
    region_instructions = place_all_robots_in_region(region)
    region_instructions_sum = sum(len(instr) for instr in region_instructions)
    assert region_instructions_sum == expected_cost


def test_part1():
    assert part1(test_regions) == 48384
