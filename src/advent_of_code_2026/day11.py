"""
--- Day 11: Sprawling Warehouse ---

The Elves bring the train to a stop at a massive storage facility that seems to go on forever. Due to its proximity to the North Pole complex, a vast array of useful things have been staged here. Today, the Elves just need to grab the official North Pole hard copy of pi.

You all make your way inside and find the on-duty warehouse manager. He explains that the bad weather recently caused a nearby tree to fall and take out the power lines for the facility. Although they managed to repair the power lines, the brief power outage had given one of the Elves an opportunity to take a walk, during which she found a particularly cool rock. When she brought the rock back, another Elf got a little too excited about it, startling yet another Elf across the warehouse, who spilled his coffee on the only computer old enough to run the warehouse logistics software that tracks where items are located.

They do have a backup copy of the warehouse logistics software (your puzzle input), but no computer to run it on. Fortunately, he does remember that the official North Pole hard copy of pi is item number 2026. You should be able to feed that item number into the software to get the location of pi.

The logistics software runs on a computer that has only a single register called the accumulator, or acc for short. The software is written in a simple but unusual assembly language which only has two instructions:

acc = acc + X takes the current value of the accumulator, adds X to it, and stores the result back into the accumulator.
acc = X - acc takes the value X, subtracts the value of the accumulator from it, and stores the result into the accumulator.
So, if the accumulator contains 11, the instruction acc = acc + -3 would change the accumulator to 8. After that, the instruction acc = 93 - acc would change the accumulator to 85.

Optionally, any instruction can be modified by a single conditional expression which appears after the instruction. This condition can be in one of two forms:

... if acc < Y means the instruction is only run if the accumulator's value is less than Y.
... if acc > Y means the instruction is only run if the accumulator's value is greater than Y.
So, if the accumulator starts with the value 90, running the instruction acc = acc + 10 if acc < 100 would change the accumulator to 100. If the same instruction were run a second time, it would do nothing, leaving 100 in the accumulator.

For example, suppose you had the following logistics software:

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
To run the program, initialize the accumulator to the item number of the item you would like to locate, 2026. Then, execute each instruction from top to bottom. Afterward, the accumulator will contain the ID of the location where that item is stored.

In the above example, running the logistics software on item number 2026 produces a location ID of 3545.

What location ID does the logistics software report for item number 2026?

--- Part Two ---

You and the other Elves head over to the location you identified. However, instead of finding the official North Pole hard copy of pi, you only find a book titled "Warehouse Logistics Software Operation Manual".

According to the manual, someone misremembered what the logistics software actually does. Rather than taking an item number and returning its location ID, the logistics software actually takes a location ID and returns the item number of the item stored there.

Location IDs are integers, but are otherwise unconstrained; they can even be negative! The Elves need the complete hard copy of pi and can't afford to miss any pieces, so you need to figure out every location ID which produces the item number of the hard copy, 2026.

In the above example, there are exactly 40 location IDs which produce item number 2026:

412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507
How many location IDs produce item number 2026?
"""
from dataclasses import dataclass
from typing import ClassVar, Callable, Mapping

from advent_of_code_2026.utils import read_day_file

type OpFunc = Callable[[int, int], int]
type CondFunc = Callable[[int, int], bool]


@dataclass(frozen=True)
class Instruction:
    op: tuple[str, int]
    condition: tuple[str, int] | None

    OPERATIONS: ClassVar[Mapping[str, OpFunc]] = {
        "+": lambda acc, value: acc + value,
        "-": lambda acc, value: value - acc,
    }

    INVERSE_OPERATIONS: ClassVar[Mapping[str, OpFunc]] = {
        "+": lambda acc, value: acc - value,
        "-": lambda acc, value: value - acc,
    }

    CONDITIONS: ClassVar[Mapping[str, CondFunc]] = {
        "<": lambda value, threshold: value < threshold,
        ">": lambda value, threshold: value > threshold,
    }

    def has_condition(self) -> bool:
        return self.condition is not None

    def satisfies_condition(self, value: int) -> bool:
        if self.condition is None:
            return True

        op_symbol, threshold = self.condition
        condition_fun = self.CONDITIONS[op_symbol]
        return condition_fun(value, threshold)

    def apply(self, value: int) -> int:
        if self.satisfies_condition(value):
            op_symbol, operand = self.op
            operation_fun = self.OPERATIONS[op_symbol]
            return operation_fun(value, operand)
        return value

    def apply_inverse(self, value: int) -> int | None:
        """Returns none if the result violates the condition"""
        op_symbol, operand = self.op
        operation_fun = self.INVERSE_OPERATIONS[op_symbol]
        result = operation_fun(value, operand)
        return result if self.satisfies_condition(result) else None


def parse_program_line(line: str) -> Instruction:
    parts = line.split(" ")
    op = (parts[3], int(parts[4]) if parts[3] == "+" else int(parts[2]))
    condition = None if len(parts) <= 5 else (parts[7], int(parts[8]))
    return Instruction(op=op, condition=condition)


def parse_program(program_str: str) -> list[Instruction]:
    lines = program_str.splitlines()
    return [parse_program_line(line) for line in lines if line != ""]


def part1(instructions: list[Instruction]) -> int:
    accumulator = 2026
    for instruction in instructions:
        accumulator = instruction.apply(accumulator)
    return accumulator


def part2(instructions: list[Instruction]) -> int:
    reversed_instructions = instructions[::-1]

    def dfs(accumulator: int, instr_idx: int) -> set[int]:
        if instr_idx == len(reversed_instructions):
            return {accumulator}

        result = set()
        reversed_instruction = reversed_instructions[instr_idx]

        # Explore branch which does apply instr_idx
        new_accumulator = reversed_instruction.apply_inverse(accumulator)
        if new_accumulator is not None:
            inclusive_results = dfs(new_accumulator, instr_idx + 1)
            result.update(inclusive_results)

        # Skip exploring the branch which does apply instr_idx
        if not reversed_instruction.satisfies_condition(accumulator):
            exclusive_results = dfs(accumulator, instr_idx + 1)
            result.update(exclusive_results)

        return result

    origins = dfs(accumulator=2026, instr_idx=0)
    return len(origins)


def main():
    input_str = read_day_file(11)
    program = parse_program(input_str)
    result_part1 = part1(program)
    print(result_part1)
    result_part2 = part2(program)
    print(result_part2)


if __name__ == "__main__":
    main()
