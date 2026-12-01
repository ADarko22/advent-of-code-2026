from advent_of_code_2026.day1 import part2, count_by_id, part1


def test_count_by_id():
    container_ids = [1, 1, 2, 1, 3, 3]
    expected_counter = {1: 3, 2: 1, 3: 2}
    assert count_by_id(container_ids) == expected_counter


def test_part1():
    container_ids = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
    expected_top_3_product = 76 * 57 * 43
    result = part1(container_ids)
    assert result == expected_top_3_product


def test_part2():
    container_ids = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
    expected_bottom_3_product = 45 * 78 * 55
    result = part2(container_ids)
    assert result == expected_bottom_3_product
