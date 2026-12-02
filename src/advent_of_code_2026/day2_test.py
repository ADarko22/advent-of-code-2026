from advent_of_code_2026.day2 import part1, part2, rearrange_program


def test_part1():
    program0 = "obbvb"
    assert part1(program0) == 16

    program1 = "roygbv"
    assert part1(program1) == 11

    program2 = "vbgyor"
    assert part1(program2) == 30

    program3 = "vvvvvv"
    assert part1(program3) == 35


def test_part2():
    program0 = "rybryb"
    # the program should be re-arranged as "rrbbyy"
    assert part2(program0) == 32

    program1 = "groovyyoyo"
    assert part2(program1) == 55

    program2 = "roygbvroygbvroygbv"
    assert part2(program2) == 103


def test_rearrange_program():
    program0 = "rybryb"
    assert rearrange_program(program0) == "rrbbyy"

    program1 = "groovyyoyo"
    assert rearrange_program(program1) == "rvgyyyoooo"