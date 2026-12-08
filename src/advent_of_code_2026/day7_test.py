from fractions import Fraction

import pytest

from advent_of_code_2026.day7 import LinearEquation, compute_positions, parse_equation
from advent_of_code_2026.utils import read_day_file


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        (
                "A is at 10606,13707",
                LinearEquation({"A": Fraction(1)}, Fraction(10606), Fraction(13707)),
        ),
        (
                "B is +17,-161 from A",
                LinearEquation(
                    {"B": Fraction(1), "A": Fraction(-1)},
                    Fraction(17),
                    Fraction(-161),
                ),
        ),
        (
                "SHOVEL is between F and C",
                LinearEquation(
                    {"SHOVEL": Fraction(2), "F": Fraction(-1), "C": Fraction(-1)},
                    Fraction(0),
                    Fraction(0),
                ),
        ),
        (
                "A is between A and B",
                LinearEquation(
                    {"A": Fraction(1), "B": Fraction(-1)},
                    Fraction(0),
                    Fraction(0),
                ),
        ),
    ],
)
def test_parse_equation(line: str, expected: LinearEquation) -> None:
    assert parse_equation(line) == expected


def test_compute_positions_example() -> None:
    instructions = """A is at 10606,13707
    B is +17,-161 from A
    C is -91,+60 from D
    E is at 10379,13888
    G is +0,-0 from H
    SHOVEL is between F and C
    F is at 9960,13817
    D is between E and B"""
    positions = compute_positions(instructions)
    assert positions["SHOVEL"] == (10185, 13797)
    assert "G" not in positions
    assert "H" not in positions
