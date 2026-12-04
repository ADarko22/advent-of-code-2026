import pytest

from advent_of_code_2026.day4 import bfs_min_instructions, part1, match_len, part2, min_instructions_length, \
    is_valid_instructions_length


@pytest.mark.parametrize("barcode,instructions,expected_match_len", [
    ("rgbrgbrgbr", "rgb", 10),
    ("rgbrgbrgbr", "rg", 2),
    ("?rv", "vr", 3),
    ("o??v???y", "oryvr", 8),
    ("??bg?v??", "bvbgbvbg", 8),
    ("??b?????", "b", 8),
    ("???", "r", 3),
])
def test_match_len(barcode: str, instructions: str, expected_match_len: int):
    assert match_len(instructions, barcode) == expected_match_len


@pytest.mark.parametrize("barcode,expected_instruction_length", [
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
])
def test_min_instruction_to_recover_barcode(barcode: str, expected_instruction_length: int):
    instruction_len = bfs_min_instructions(barcode)
    assert instruction_len == expected_instruction_length


def test_part1():
    barcodes = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]
    assert part1(barcodes) == 16


@pytest.mark.parametrize("barcode,instructions_len,expected_result", [
    ("rgbrgbrgbr", 2, False),
    ("rgbrgbrgbr", 3, True),
    ("?rv", 2, True),
    ("o??v???y", 8, True),
    ("??bg?v??", 8, True),
    ("??b?????", 8, True),
    ("???", 3, True),
])
def test_is_valid_instructions_length(barcode: str, instructions_len: int, expected_result: bool):
    result = is_valid_instructions_length(barcode, instructions_len)
    assert result == expected_result


@pytest.mark.parametrize("barcode,expected_instruction_length", [
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
])
def test_min_instructions_length(barcode: str, expected_instruction_length: int):
    assert min_instructions_length(barcode) == expected_instruction_length


def test_part2():
    big_barcode = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
    assert part2(big_barcode) == 16
