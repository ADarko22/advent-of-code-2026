from advent_of_code_2026.day6 import parse_light_connections, part1

test_input = "7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3"
expected_connections = {1: {3, 4, 6},
                        2: {5, 9},
                        3: {1, 8},
                        4: {1, 9},
                        5: {2, 6, 7},
                        6: {1, 5, 8, 9},
                        7: {5, 8},
                        8: {3, 6, 7},
                        9: {2, 4, 6}}


def test_parse_light_connections():
    light_connections = parse_light_connections(test_input)
    assert light_connections == expected_connections


def test_part1():
    mid_grid = part1(expected_connections)
    assert mid_grid == 6
