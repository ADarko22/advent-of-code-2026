import pytest

from advent_of_code_2026.day7 import parse_instruction, Instruction, ExactPositionInstruction, \
    RelativePositionInstruction, InBetweenPositionInstruction, compute_positions

test_input_str = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""


@pytest.mark.parametrize(
    "instruction_str,expected_instruction",
    [
        ("A is at 10606,13707", Instruction("A", ExactPositionInstruction((10606, 13707)))),
        ("B is +17,-161 from A", Instruction("B", RelativePositionInstruction("A", (17, -161)))),
        ("SHOVEL is between F and C", Instruction("SHOVEL", InBetweenPositionInstruction("F", "C"))),
    ]
)
def test_parse_instruction(instruction_str: str, expected_instruction: Instruction):
    assert parse_instruction(instruction_str) == expected_instruction


def test_compute_positions():
    positions = compute_positions(test_input_str)
    assert positions['SHOVEL'] == (10185, 13797)
