"""
--- Day 7: Lava Flows ---

The Elves bring the train to a stop at the base of a large volcano. An entire barrel of quantum uncertainty has been buried here under the ash and volcanic rock for security reasons.

For additional security reasons (and definitely not just because the Elf responsible for bringing the shovel forgot to bring the shovel), the Elves didn't bring the shovel.

Fortunately, there is an emergency backup shovel nearby, which can be found by following the very convenient emergency backup shovel location instructions (your puzzle input) that one of the Elves keeps taped to the inside of his hat at all times.

The location instructions describe a set of 2D locations, each named by a unique sequence of capital letters. The locations are described in the following ways:

X is at 123,456 means that location X is at coordinates 123,456.
Y is -2,+8 from X means that location Y's coordinates can be found by starting at location X and then going -2,+8 from there. (So, if X were at 123,456, then Y would be at 121,464.)
Z is between X and Y means that location Z is exactly halfway between locations X and Y. (So, if X were at 123,456 and Y were at 121,464, then Z would be at 122,460.)
For example:

A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
You can find the SHOVEL by following the instructions as necessary:

SHOVEL is between F and C. F is at 9960,13817, but C is unknown.
C is -91,+60 from D, but the location of D is unknown.
D is between E (at 10379,13888) and B (unknown).
B is +17,-161 from A (which is at 10606,13707). So, B must be at 10623,13546.
Now that B and E are known, D must be exactly halfway between them at 10501,13717.
That means C must be at 10410,13777 (-91,+60 from D).
Since SHOVEL is exactly halfway between F (9960,13817) and C, SHOVEL must be at 10185,13797.
So, in this example, the SHOVEL is at 10185,13797.

As he hands you the document from the inside of his hat, the Elf warns you to be careful; there are a lot of extra unrelated instructions in there for non-shovel things. What are the coordinates of the SHOVEL?

--- Part Two ---

The Elves excitedly locate the shovel under a pile of excellent metamorphic rocks! Unfortunately, there's another problem.

As an even further layer of security, the Elves also don't actually know where the barrel of quantum uncertainty was buried.

Fortunately, the Elf who gave you the instructions remembers one important detail: they buried it under a giant X.

Check your location instructions again. What are the coordinates of the X?
"""
import re
from dataclasses import dataclass
from typing import Protocol

from advent_of_code_2026.utils import read_day_file

resolved_positions: dict[str, tuple[int, int]] = {}


class PositionInstruction(Protocol):
    def get_position(self) -> tuple[int, int]:
        ...


@dataclass(frozen=True)
class ExactPositionInstruction(PositionInstruction):
    _location: tuple[int, int]

    def get_position(self) -> tuple[int, int]:
        return self._location


@dataclass(frozen=True)
class RelativePositionInstruction(PositionInstruction):
    relative_item: str
    _relative_position: tuple

    def get_position(self) -> tuple[int, int]:
        rel_item_pos = resolved_positions[self.relative_item]
        return rel_item_pos[0] + self._relative_position[0], rel_item_pos[1] + self._relative_position[1]


@dataclass(frozen=True)
class InBetweenPositionInstruction(PositionInstruction):
    from_item: str
    to_item: str

    def get_position(self) -> tuple[int, int]:
        from_item_pos = resolved_positions[self.from_item]
        to_item_pos = resolved_positions[self.to_item]
        return (from_item_pos[0] + to_item_pos[0]) // 2, (from_item_pos[1] + to_item_pos[1]) // 2


@dataclass(frozen=True)
class Instruction:
    item: str
    position_instruction: PositionInstruction


def parse_instruction(instruction: str) -> Instruction:
    exact_position_regex = r"(\w+) is at (\d+),(\d+)"
    relative_position_regex = r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)"
    in_between_position_regex = r"(\w+) is between (\w+) and (\w+)"

    if re.match(exact_position_regex, instruction):
        matches = re.findall(exact_position_regex, instruction)
        exact_position = ExactPositionInstruction((int(matches[0][1]), int(matches[0][2])))
        return Instruction(matches[0][0], exact_position)
    elif re.match(relative_position_regex, instruction):
        matches = re.findall(relative_position_regex, instruction)
        relative_position = RelativePositionInstruction(matches[0][3], (int(matches[0][1]), int(matches[0][2])))
        return Instruction(matches[0][0], relative_position)
    elif re.match(in_between_position_regex, instruction):
        matches = re.findall(in_between_position_regex, instruction)
        in_between_position = InBetweenPositionInstruction(matches[0][1], matches[0][2])
        return Instruction(matches[0][0], in_between_position)

    raise ValueError(f"Invalid instruction: {instruction}")


def parse_instructions(instructions_str: str) -> dict[str, Instruction]:
    instructions_str = instructions_str.split("\n")
    instructions_map: dict[str, Instruction] = {}
    for instruction in instructions_str:
        instruction = parse_instruction(instruction)
        instructions_map[instruction.item] = instruction
    return instructions_map


def compute_positions(instructions_str: str):
    instructions = parse_instructions(instructions_str)

    # build a dependency graph
    depends_on_map: dict[str, set[str]] = {}
    depended_by_map: dict[str, set[str]] = {}
    independent_instructions: set[str] = set()

    for instruction in instructions.values():
        if isinstance(instruction.position_instruction, ExactPositionInstruction):
            independent_instructions.add(instruction.item)

        elif isinstance(instruction.position_instruction, RelativePositionInstruction):
            p_instr: RelativePositionInstruction = instruction.position_instruction

            depends_on_map.setdefault(instruction.item, set()).add(p_instr.relative_item)

            depended_by_map.setdefault(p_instr.relative_item, set()).add(instruction.item)

        elif isinstance(instruction.position_instruction, InBetweenPositionInstruction):
            p_instr: InBetweenPositionInstruction = instruction.position_instruction

            depends_on_map.setdefault(instruction.item, set()).add(p_instr.from_item)
            depends_on_map.setdefault(instruction.item, set()).add(p_instr.to_item)

            depended_by_map.setdefault(p_instr.from_item, set()).add(instruction.item)
            depended_by_map.setdefault(p_instr.to_item, set()).add(instruction.item)

    # resolve coordinates by processing
    while len(independent_instructions) > 0:
        ind_instr = independent_instructions.pop()
        instr = instructions[ind_instr]
        resolved_positions[instr.item] = instr.position_instruction.get_position()

        for instr in depended_by_map[ind_instr] if ind_instr in depended_by_map else []:
            depends_on_map[instr].remove(ind_instr)

            if len(depends_on_map[instr]) == 0:
                independent_instructions.add(instr)

    return resolved_positions


def main():
    input_str = read_day_file(7)
    positions = compute_positions(input_str)
    result_part1 = positions['SHOVEL']
    print(result_part1)
    result_part2 = positions['X']
    print(result_part2)


if __name__ == "__main__":
    main()
