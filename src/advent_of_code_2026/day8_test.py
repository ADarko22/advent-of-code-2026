import pytest

from advent_of_code_2026.day8 import (
    build_password,
    build_password_fast, find_step_that_wrote,
)


@pytest.mark.parametrize("seed", ["ab", "abcde"])
def test_reverse_password_matches_forward_build(seed: str) -> None:
    # Verify seed indices, exact step block boundaries, and multi-jump chains.
    expected = build_password(seed=seed, password_start=1, password_len=500)
    assert build_password_fast(seed=seed, password_start=1, password_len=500) == expected


def test_find_step_that_wrote_exact_past_float_precision() -> None:
    # Step 10^16 sits around index ~5*10^31, far beyond 53-bit IEEE-754 float precision.
    seed_length = 8
    step = 10 ** 16
    block_start = seed_length + (step - 1) * step // 2
    block_end = block_start + step - 1

    assert find_step_that_wrote(block_start - 1, seed_length) == step - 1
    assert find_step_that_wrote(block_start, seed_length) == step
    assert find_step_that_wrote(block_end, seed_length) == step
    assert find_step_that_wrote(block_end + 1, seed_length) == step + 1


def test_build_password() -> None:
    password = build_password(seed="abcde", password_start=60, password_len=8)
    assert password == "dceacbed"


def test_build_password_fast() -> None:
    password = build_password_fast(seed="abcde", password_start=100000000000060, password_len=8)
    assert password == "edebcaac"
