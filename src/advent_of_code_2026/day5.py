"""
--- Day 5: Rhythmic Factory ---

You exit the mountain pass and turn the corner to arrive at some kind of large manufacturing facility. Although the facility produces a vast assortment of useful components, what you're here for today is multiple large tanks of magic smoke.

The Elves don't need any help loading the magic smoke onto the train, so you spend a few minutes exploring the interesting machines in the facility. In one room, a group of Elves is struggling to operate what appears to be a normal microwave.

As you approach, you discover that the Elves are just trying to figure out how to input the appropriate cook time for their lunch. Once you're close enough to read the button labels, you immediately realize the problem: this isn't actually a normal microwave at all. It's a fancy microwave.

Fancy microwaves are similar to normal microwaves. They have a screen which can display digits, and they have buttons that let you input the cook time. However, one important difference is that fancy microwaves have unusual buttons (for optimized product experience ergonomics, apparently).

The screen initially displays the value 0. The available buttons (your puzzle input) might be any of the following, where A and B are placeholders for numbers:

[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.

Rather than call you every time they want to cook something in the microwave, the Elves would like to know every number that they can reach with at most three button presses (starting from the screen displaying 0).

For example, suppose the fancy microwave had these buttons:

[9] [*9] [/2] [1->9] [oct] [bksp]

Starting from 0, you could obtain the following numbers with at most three button presses (where each number is followed by an example method to obtain it):

0: (no buttons pushed)
1: [9][oct][bksp]
2: [9][/2][/2]
4: [9][/2]
5: [9][oct][/2]
8: [9][*9][bksp]
9: [9]
11: [9][oct]
13: [9][oct][oct]
36: [9][/2][*9]
40: [9][*9][/2]
49: [9][9][/2]
81: [9][*9]
89: [9][*9][1->9]
99: [9][9]
119: [9][oct][9]
121: [9][*9][oct]
143: [9][9][oct]
729: [9][*9][*9]
819: [9][*9][9]
891: [9][9][*9]
999: [9][9][9]
The sum of all of these numbers (counting each distinct number only once) is 4268.

Considering just the buttons on the Elves' fancy microwave, what is the sum of every number reachable in at most three button presses?

--- Part Two ---

Sometimes, when their code is compiling, the Elves have time for more than three button presses. They'd like to know every number they can make using the buttons on the fancy microwave.

Of course, even fancy microwaves have limits, regardless of what the fancy salespeople want you to believe. In this case, the fancy microwave's screen can only display at most four digits. As a safety feature, if a button would cause the value displayed by the screen to exceed four digits, that button instead does nothing.

So, if the displayed value were 4096, pushing [*2] would change the value to 8192. However, pushing [*2] while the screen shows 8192 would have no effect, leaving the displayed value as 8192.

Consider the above example again. Starting from 0, you could obtain many different numbers with any number of button presses. The sum of every distinct number you could obtain is 35332647.

What is the sum of every number reachable in any number of button presses?
"""
import re
from collections import deque
from dataclasses import dataclass
from enum import Enum, auto
from typing import Callable

from advent_of_code_2026.utils import read_day_file


def _require_arg(arg: int | None, name: str = "arg1") -> int:
    if arg is None:
        raise ValueError(f"Missing required argument: {name}")
    return arg


def _append(val: int, arg1: int | None, _: int | None) -> int:
    a1 = _require_arg(arg1)
    return int(f"{val}{a1}") if val != 0 else a1


def _multiply(val: int, arg1: int | None, _: int | None) -> int:
    return val * _require_arg(arg1)


def _divide(val: int, arg1: int | None, _: int | None) -> int:
    return val // _require_arg(arg1)


def _replace(val: int, arg1: int | None, arg2: int | None) -> int:
    a1 = _require_arg(arg1, "arg1")
    a2 = _require_arg(arg2, "arg2")
    return int(str(val).replace(str(a1), str(a2)))


def _octal(val: int, *_: int | None) -> int:
    if val < 0:
        raise ValueError("Val cannot be negative")
    return int(oct(val)[2:])


def _backspace(val: int, *_: int | None) -> int:
    return val // 10


class ButtonType(Enum):
    APPEND = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    REPLACE = auto()
    OCTAL = auto()
    BACKSPACE = auto()

    def apply(self, current_value: int, arg1: int | None = None, arg2: int | None = None) -> int:
        return _ACTIONS[self](current_value, arg1, arg2)


ActionFn = Callable[[int, int | None, int | None], int]
_ACTIONS: dict[ButtonType, ActionFn] = {
    ButtonType.APPEND: _append,
    ButtonType.MULTIPLY: _multiply,
    ButtonType.DIVIDE: _divide,
    ButtonType.REPLACE: _replace,
    ButtonType.OCTAL: _octal,
    ButtonType.BACKSPACE: _backspace,
}


@dataclass(frozen=True)
class Button:
    type: ButtonType
    arg1: int | None = None
    arg2: int | None = None

    def apply_action(self, current_value: int, button_limit: int | None = None) -> int:
        new_value = self.type.apply(current_value, self.arg1, self.arg2)
        return new_value \
            if button_limit is None or new_value < button_limit \
            else current_value


def parse_buttons(input_str: str) -> list[Button]:
    buttons: list[Button] = []

    for token in input_str.split():
        if m := re.fullmatch(r"\[(\d)]", token):
            buttons.append(Button(ButtonType.APPEND, int(m.group(1))))

        elif m := re.fullmatch(r"\[\*(\d)]", token):
            buttons.append(Button(ButtonType.MULTIPLY, int(m.group(1))))

        elif m := re.fullmatch(r"\[/(\d)]", token):
            buttons.append(Button(ButtonType.DIVIDE, int(m.group(1))))

        elif m := re.fullmatch(r"\[(\d)->(\d)]", token):
            buttons.append(Button(ButtonType.REPLACE, int(m.group(1)), int(m.group(2))))

        elif token == "[oct]":
            buttons.append(Button(ButtonType.OCTAL))

        elif token == "[bksp]":
            buttons.append(Button(ButtonType.BACKSPACE))

    return buttons


def sum_distinct_combinations_of_k_buttons(buttons: list[Button], k: int) -> int:
    n = len(buttons)
    distinct_results = set[int]()

    def combinations_of_k(current_val: int, depth: int = 0):
        if depth == k:
            distinct_results.add(current_val)
            return

        for idx in range(n):
            button = buttons[idx]
            new_val = button.apply_action(current_val)
            combinations_of_k(new_val, depth + 1)

    combinations_of_k(0)

    return sum(distinct_results)


def sum_distinct_any_combinations_of_buttons(buttons: list[Button], button_limit: int) -> int:
    n = len(buttons)

    values_seen = [False] * button_limit
    values_to_visit = deque[int]([0])

    while values_to_visit:
        val = values_to_visit.popleft()
        values_seen[val] = True

        for idx in range(n):
            new_val = buttons[idx].apply_action(val, button_limit)

            if not values_seen[new_val]:
                values_seen[idx] = True
                values_to_visit.append(new_val)

    values = [num for num, seen in enumerate(values_seen) if seen]
    return sum(values)


def part1(buttons: list[Button]) -> int:
    return sum_distinct_combinations_of_k_buttons(buttons, k=3)


def part2(buttons: list[Button]) -> int:
    return sum_distinct_any_combinations_of_buttons(buttons, button_limit=10000)


def main():
    input_str = read_day_file(5)
    buttons = parse_buttons(input_str)
    result_part1 = part1(buttons)
    print(result_part1)
    result_part2 = part2(buttons)
    print(result_part2)


if __name__ == "__main__":
    main()
