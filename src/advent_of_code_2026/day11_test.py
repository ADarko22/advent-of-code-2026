import pytest

from advent_of_code_2026.day11 import Instruction, parse_program_line, part1, parse_program, part2

test_program = """
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

@pytest.mark.parametrize(
    "program_line, expected",[
        ("acc = acc + 48 if acc < 460", Instruction(op=("+", 48), condition=("<", 460))),
        ("acc = 1538 - acc", Instruction(op=("-", 1538), condition=None)),
        ("acc = 4773 - acc if acc > 2385", Instruction(op=("-", 4773), condition=(">", 2385))),
    ]
)
def test_parse_program_line(program_line: str, expected: Instruction):
    assert parse_program_line(program_line) == expected

def test_part1():
    instructions = parse_program(test_program)
    assert part1(instructions) == 3545

def test_part2():
    instructions = parse_program(test_program)
    assert part2(instructions) == 40