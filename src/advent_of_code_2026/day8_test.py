from advent_of_code_2026.day8 import build_password


def test_build_password():
    password = build_password(seed="abcde", password_start=60, password_len=8)
    assert password == "dceacbed"
    password = build_password(seed="abcde", password_start=100000000000060, password_len=8)
    assert password == "edebcaac"
