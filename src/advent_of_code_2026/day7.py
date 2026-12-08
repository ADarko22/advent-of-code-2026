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

from __future__ import annotations

import re
from dataclasses import dataclass
from fractions import Fraction

from advent_of_code_2026.utils import read_day_file

Point = tuple[int, int]

EXACT_LOCATION_RE = re.compile(r"^(\w+) is at (-?\d+),(-?\d+)$")
RELATIVE_LOCATION_RE = re.compile(r"^(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)$")
MIDPOINT_LOCATION_RE = re.compile(r"^(\w+) is between (\w+) and (\w+)$")


def _add_coefficient(
        coefficients: dict[str, Fraction],
        location: str,
        amount: Fraction | int,
) -> None:
    """Add `amount` to `location`'s coefficient, dropping zeros."""
    total = coefficients.get(location, Fraction(0)) + amount
    if total == Fraction(0):
        coefficients.pop(location, None)
    else:
        coefficients[location] = total


def parse_equation(line: str) -> LinearEquation:
    """Rewrite one puzzle instruction into `sum(coefficient * location) = (x, y)` form."""
    stripped_line = line.strip()
    coefficients: dict[str, Fraction] = {}

    if match := EXACT_LOCATION_RE.match(stripped_line):
        # `target is at x,y`  -->  1*target = (x, y)
        target, x, y = match.groups()
        _add_coefficient(coefficients, target, 1)
        return LinearEquation(coefficients, Fraction(int(x)), Fraction(int(y)))

    if match := RELATIVE_LOCATION_RE.match(stripped_line):
        # `target is dx,dy from reference`  -->  target = reference + (dx, dy)
        #                                   -->  1*target - 1*reference = (dx, dy)
        target, dx, dy, reference = match.groups()
        _add_coefficient(coefficients, target, 1)
        _add_coefficient(coefficients, reference, -1)
        return LinearEquation(coefficients, Fraction(int(dx)), Fraction(int(dy)))

    if match := MIDPOINT_LOCATION_RE.match(stripped_line):
        # `midpoint is between first and second`  -->  midpoint = (first + second) / 2
        #                                         -->  2*midpoint - 1*first - 1*second = (0, 0)
        midpoint, first, second = match.groups()
        _add_coefficient(coefficients, midpoint, 2)
        _add_coefficient(coefficients, first, -1)
        _add_coefficient(coefficients, second, -1)
        return LinearEquation(coefficients, Fraction(0), Fraction(0))

    raise ValueError(f"Invalid instruction: {stripped_line!r}")


def parse_equations(instructions: str) -> list[LinearEquation]:
    return [parse_equation(line) for line in instructions.splitlines() if line.strip()]


@dataclass(frozen=True)
class LinearEquation:
    """One linear equation between locations, e.g. `2*A - 1*B - 1*C = (0, 0)`.

    No clue ever mixes an x-coordinate with a y-coordinate, and every clue puts the
    exact same left-hand side on both axes. For example, `A is +5,-3 from B` means:
      - for x:  1*A_x - 1*B_x =  5
      - for y:  1*A_y - 1*B_y = -3

    So we store the shared left-hand side once in `coefficients` (keeping only non-zero
    entries) and track the two right-hand numbers in `constant_x` and `constant_y`.

    We use exact `Fraction` values instead of `float` or `//` so midpoints never lose
    `1/2` remainders and opposite terms always cancel to exact `0`.
    """

    coefficients: dict[str, Fraction]
    constant_x: Fraction
    constant_y: Fraction

    def scale_to_one(self, location: str) -> LinearEquation:
        """Divide the whole equation so `location` has coefficient 1.

        Example: `2*A - 1*B = (10, 4)` scaled for `A` becomes `1*A - 1/2*B = (5, 2)`.
        """
        divisor = self.coefficients[location]
        return LinearEquation(
            coefficients={name: coeff / divisor for name, coeff in self.coefficients.items()},
            constant_x=self.constant_x / divisor,
            constant_y=self.constant_y / divisor,
        )

    def cancel(self, location: str, using: LinearEquation) -> LinearEquation:
        """Remove `location` from this equation by subtracting a scaled copy of `using`.

        Example:
            - cancelling `A` from `3*A + 1*B = 50`
            - using `1*A - 1*B = 10`
            - subtracts `3x` the second equation from the first: `(3*A + B) - 3*(A - B) = 50 - 30` -> `4*B = 20`.
        """
        # Pick the exact multiplier so `self.coeff - multiplier * using.coeff == 0`.
        multiplier = self.coefficients[location] / using.coefficients[location]
        updated_coefficients = dict(self.coefficients)

        for name, other_coeff in using.coefficients.items():
            _add_coefficient(updated_coefficients, name, -multiplier * other_coeff)

        return LinearEquation(
            coefficients=updated_coefficients,
            constant_x=self.constant_x - multiplier * using.constant_x,
            constant_y=self.constant_y - multiplier * using.constant_y,
        )

    def is_contradiction(self) -> bool:
        """True when every location canceled out, leaving an impossible `0 = non-zero`."""
        return not self.coefficients and (self.constant_x != 0 or self.constant_y != 0)

    def solved_integer_point(self) -> Point | None:
        """Return `(x, y)` as ints if this equation pins one location to integer coords."""
        if len(self.coefficients) != 1:
            return None

        (coeff,) = self.coefficients.values()
        x = self.constant_x / coeff
        y = self.constant_y / coeff
        return (int(x), int(y)) if x.denominator == 1 and y.denominator == 1 else None


def pass_1_forward_elimination(equations: list[LinearEquation]) -> dict[str, LinearEquation]:
    """Pass 1 (Forward Elimination): turn equations into one substitution rule per location.

    Each stored entry `rules[name]` is scaled to `1*name + (later locations) = (x, y)`.

    Pick the alphabetically first remaining location, because cancelling `first_location` removes it
    and can only add locations strictly later in the alphabet (from `rules[first_location]`).
    That pushes strictly forward through a finite set of names,
    so the loop always terminates with no circular substitutions.

    Mini walkthrough:
      1. `1*A - 1*B = 10` -> nothing owns `A` yet -> store `rules["A"]: 1*A - 1*B = 10`
      2. `3*A + 1*B = 50` -> `A` is already owned -> cancel `A` by subtracting `3x` `rules["A"]`:
                             `(3*A + B) - 3*(A - B) = 50 - 30` -> `4*B = 20`
                             scale to 1 -> store `rules["B"]: 1*B = 5`
    """
    rules_by_location: dict[str, LinearEquation] = {}

    for equation in equations:
        while equation.coefficients:
            first_location = min(equation.coefficients)
            if first_location not in rules_by_location:
                # Claim `first_location` as the owner of this equation, scaled to 1.
                rules_by_location[first_location] = equation.scale_to_one(first_location)
                break

            # `first_location` is already owned by an earlier rule: cancel it out so
            # only alphabetically later locations remain, then repeat.
            equation = equation.cancel(first_location, using=rules_by_location[first_location])

        # If every location canceled out: `0 = (0, 0)` was a redundant clue (ignored),
        # while `0 = non-zero` means the clues contradict each other.
        if equation.is_contradiction():
            raise ValueError("Contradictory clues: no coordinates satisfy all instructions")

    return rules_by_location


def pass_2_back_substitute(rules_by_location: dict[str, LinearEquation], ) -> dict[str, LinearEquation]:
    """Pass 2 (Back-Substitution): plug later rules back into earlier ones (`Z -> A`).

    Continuing the mini walkthrough from Pass 1:
      - `rules["A"]`: `1*A - 1*B = 10`
      - `rules["B"]`: `      1*B =  5`

    One reverse pass (`Z -> A`) is enough because we simplify later locations first,
    by the time we reach `owner`, every later rule `simplified[loc]` (`loc > owner`)
    has already had all other owned locations canceled out of it.
    It therefore mentions ONLY `loc` itself plus unowned locations (names not in `simplified`).
    Cancelling `loc` can never:
      - introduce a new owned location we missed,
      - accidentally cancel another location queued in `replaceable_locations`, or
      - change `owner`'s own `1*owner` term.

    In the example, cancelling `B` from `1*A - 1*B = 10` using `1*B = 5` subtracts
    `-1x` the `B` rule, turning `rules["A"]` directly into `1*A = 15`.
    """
    simplified = dict(rules_by_location)

    for owner in sorted(simplified, reverse=True):
        equation = simplified[owner]
        replaceable_locations = [
            location
            for location in equation.coefficients
            if location != owner and location in simplified
        ]

        for location in replaceable_locations:
            equation = equation.cancel(location, using=simplified[location])

        simplified[owner] = equation

    return simplified


def extract_known_positions(simplified_rules: dict[str, LinearEquation], ) -> dict[str, Point]:
    """Read off every location pinned down to exact integer coordinates.

    After Pass 2, every extra location still mentioned in a rule (e.g. `H` in `1*G - 1*H = (0, 0)`)
    is guaranteed to be *unowned* (if `H` had its own rule, Pass 2 would have canceled it out).

    Pass 1 rules out contradictions and unowned locations have no rule constraining them.

    We can compute the position points and obtain three cases:
     - 1 location left (`1*A = (100, 200)`): independent of all free choices -> unique.
     - 2+ locations left (`1*G - 1*H = (0, 0)`): moves whenever `H` slides -> not unique.
     - Unowned locations (`H`): free choices themselves -> never unique.
    """
    positions: dict[str, Point] = {}
    for location, equation in simplified_rules.items():
        # Unresolved rules (2+ locations left) and midpoints landing on half-integers
        # (like `15552.5`) return None and are omitted from integer coordinate results.
        if (point := equation.solved_integer_point()) is not None:
            positions[location] = point
    return positions


def compute_positions(instructions: str) -> dict[str, Point]:
    """Solve all uniquely determined integer coordinates using the Gaussian elimination
    two-pass algorithm to Reduced Row Echelon Form (staircase form).
    """
    equations = parse_equations(instructions)
    rules_by_location = pass_1_forward_elimination(equations)
    simplified_rules = pass_2_back_substitute(rules_by_location)
    return extract_known_positions(simplified_rules)


def main() -> None:
    positions = compute_positions(read_day_file(7))
    print(f"Part 1 (SHOVEL): {positions.get('SHOVEL')}")
    print(f"Part 2 (X): {positions.get('X')}")


if __name__ == "__main__":
    main()
