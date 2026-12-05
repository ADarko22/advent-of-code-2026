import pytest

from advent_of_code_2026.day5 import Button, parse_buttons, ButtonType, part1, part2


@pytest.mark.parametrize(
    "button_type, val, arg1, arg2, expected",
    [
        # APPEND
        (ButtonType.APPEND, 0, 1, None, 1),
        (ButtonType.APPEND, 1, 1, None, 11),
        (ButtonType.APPEND, 12, 3, None, 123),
        (ButtonType.APPEND, -5, 3, None, -53),

        # MULTIPLY
        (ButtonType.MULTIPLY, 0, 1, None, 0),
        (ButtonType.MULTIPLY, 5, 5, None, 25),
        (ButtonType.MULTIPLY, -4, 3, None, -12),

        # DIVIDE
        (ButtonType.DIVIDE, 0, 5, None, 0),
        (ButtonType.DIVIDE, 10, 5, None, 2),
        (ButtonType.DIVIDE, 10, 3, None, 3),

        # REPLACE
        (ButtonType.REPLACE, 121, 1, 9, 929),
        (ButtonType.REPLACE, 123, 4, 9, 123),  # digit not present -> unchanged

        # OCTAL
        (ButtonType.OCTAL, 0, None, None, 0),
        (ButtonType.OCTAL, 8, None, None, 10),
        (ButtonType.OCTAL, 10, None, None, 12),

        # BACKSPACE
        (ButtonType.BACKSPACE, 123, None, None, 12),
        (ButtonType.BACKSPACE, 5, None, None, 0),
        (ButtonType.BACKSPACE, 0, None, None, 0),
    ],
)
def test_button_apply_action(
        button_type: ButtonType,
        val: int,
        arg1: int | None,
        arg2: int | None,
        expected: int,
):
    button = Button(button_type, arg1, arg2)
    assert button.apply_action(val) == expected


@pytest.mark.parametrize(
    "button_type, val, arg1, arg2, expected_exc",
    [
        (ButtonType.DIVIDE, 10, 0, None, ZeroDivisionError),
        (ButtonType.OCTAL, -5, None, None, ValueError),
        (ButtonType.MULTIPLY, 5, None, None, ValueError),  # if using _require_arg
        (ButtonType.REPLACE, 123, 1, None, ValueError),  # missing arg2
    ],
)
def test_button_apply_action_errors(
        button_type: ButtonType,
        val: int,
        arg1: int | None,
        arg2: int | None,
        expected_exc: type[Exception],
):
    button = Button(button_type, arg1, arg2)
    with pytest.raises(expected_exc):
        button.apply_action(val)


@pytest.mark.parametrize(
    "input_str,expected_buttons",
    [
        ("[9] [*9] [/2] [1->9] [oct] [bksp]", [
            Button(ButtonType.APPEND, arg1=9),
            Button(ButtonType.MULTIPLY, arg1=9),
            Button(ButtonType.DIVIDE, arg1=2),
            Button(ButtonType.REPLACE, arg1=1, arg2=9),
            Button(ButtonType.OCTAL),
            Button(ButtonType.BACKSPACE),
        ]),
        ("[1] [*6] [8] [0->5] [/3] [oct] [bksp] [1->9] [*7]", [
            Button(ButtonType.APPEND, arg1=1),
            Button(ButtonType.MULTIPLY, arg1=6),
            Button(ButtonType.APPEND, arg1=8),
            Button(ButtonType.REPLACE, arg1=0, arg2=5),
            Button(ButtonType.DIVIDE, arg1=3),
            Button(ButtonType.OCTAL),
            Button(ButtonType.BACKSPACE),
            Button(ButtonType.REPLACE, arg1=1, arg2=9),
            Button(ButtonType.MULTIPLY, arg1=7),

        ])
    ]
)
def test_parse_buttons(input_str: str, expected_buttons: list[Button]):
    assert parse_buttons(input_str) == expected_buttons


# [9] [*9] [/2] [1->9] [oct] [bksp]
test_buttons = [
    Button(ButtonType.APPEND, arg1=9),
    Button(ButtonType.MULTIPLY, arg1=9),
    Button(ButtonType.DIVIDE, arg1=2),
    Button(ButtonType.REPLACE, arg1=1, arg2=9),
    Button(ButtonType.OCTAL),
    Button(ButtonType.BACKSPACE),
]


def test_part1():
    expected_result = 4268
    assert part1(test_buttons) == expected_result


def test_part2():
    expected_result = 35332647
    assert part2(test_buttons) == expected_result
