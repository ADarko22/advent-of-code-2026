"""
--- Day 6: Obscured Airfield ---

Visibility from the storms is so bad that you don't even notice the towering control tower until you're almost right next to it. Although there haven't been any planes in or out recently, an entire delivery of pixie dust is still here from one of the last planes that made it in. Since it's not a very safe substance to handle, the Elves shoo you away while they transfer it to the train.

Because no planes are flying, the airfield staff are taking this opportunity to install a completely new airfield lighting system. The lighting system is a large, square grid of lights; each light is connected to the orthogonally (not diagonally) adjacent lights by wires.

There's just one problem: the lighting system is currently all tangled up, and the Elves are having trouble untangling it. Fortunately, it comes with an instruction manual (your puzzle input) which describes which lights are connected to which other lights.

For example, suppose you had the following instruction manual:

7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
Each line of text contains the ID of a light, a dash, and then a comma-separated list of other light IDs that the first light is connected to. So, the line 7-8 means "light 7 is connected to light 8", while the line 5-7,6,2 means "light 5 is connected to light 7, light 6, and light 2" (but says nothing about whether lights 7, 6, or 2 are connected with each other). Connections aren't directional; 1-2 means the same thing as 2-1.

Visually, the above example unfolds into the following shape:

4--9--2
|  |  |
1--6--5
|  |  |
3--8--7
To begin, the Elves would like to know the ID of the light which is exactly in the middle of the grid. In the above example, the ID of the light in the middle of the grid is 6.

Analyze the wire connections described in the instruction manual. What is the ID of the light which is exactly in the middle of the grid?

--- Part Two ---

Based on your analysis, the Elves start to untangle the giant grid of lights and wires. Directly connected lights are all the same distance apart, and the wires neatly form squares with lights at the corners. However, they quickly realize a new problem: they don't know the correct orientation for the grid!

Fortunately, the lighting system also comes with a method that can be used to set up the grid in exactly the correct orientation by putting the lights with IDs 1, 2, and 3 at specific coordinates:

The light with ID 1 goes at coordinates 47,30.
The light with ID 2 goes at coordinates 29,59.
The light with ID 3 goes at coordinates 56,35.
After flipping and rotating the grid appropriately to line up those lights at the necessary positions, the lighting system is correctly oriented.

In the above example, if you were to instead place the light with ID 1 at 11,20, place the light with ID 2 at 10,22, and place the light with ID 3 at 12,20, then the light with ID 7 would end up at coordinates 12,22. (This example uses much smaller coordinates for light IDs 1, 2, and 3 because it unfolds into a much smaller shape than your actual input. Your actual input should use the three coordinates in the list above.)

Once the lighting system is correctly positioned, what are the coordinates of the light with ID 2026?
"""

from advent_of_code_2026.utils import read_day_file

Point = tuple[int, int]


def parse_light_connections(input_str: str) -> dict[int, set[int]]:
    rows = input_str.split("\n")
    connections: dict[int, set[int]] = {}

    def _process_row(row_str: str):
        parts = row_str.split("-")
        key = int(parts[0])
        values = {int(x) for x in parts[1].split(",")}
        connections.setdefault(key, set()).update(values)
        for value in values:
            connections.setdefault(value, set()).add(key)

    for row in rows:
        _process_row(row)

    return connections


def build_grid(light_connections: dict[int, set[int]]) -> list[list[int]]:
    top_left_corner = 0
    for light_id, connections in light_connections.items():
        if len(connections) == 2:
            top_left_corner = light_id
            break

    top_left_corner_connections = list(light_connections[top_left_corner])
    grid: list[list[int]] = [
        [top_left_corner, top_left_corner_connections[0]],
        [top_left_corner_connections[1]],
    ]

    # Fill first two rows
    col = 1
    while True:
        light = grid[0][col]
        next_lights = [l for l in light_connections[light] if l != grid[0][col - 1]]

        if len(next_lights) == 2:
            if len(light_connections[next_lights[0]]) == 4:
                grid[1].append(next_lights[0])
                grid[0].append(next_lights[1])
            else:
                grid[1].append(next_lights[1])
                grid[0].append(next_lights[0])

        elif len(next_lights) == 1:
            grid[1].append(next_lights[0])
            break

        col += 1

    # Fill remaining rows
    cols = len(grid[0])
    row = 1
    while row < len(grid):
        next_row: list[int] = []
        for c in range(cols):
            curr_light = grid[row][c]

            placed_lights = {grid[row - 1][c]}
            if c > 0:
                placed_lights.add(grid[row][c - 1])
            if c < cols - 1:
                placed_lights.add(grid[row][c + 1])

            not_filled = light_connections[curr_light] - placed_lights
            if len(not_filled) == 1:
                next_row.append(not_filled.pop())

        if next_row:
            grid.append(next_row)
        row += 1
    return grid


def part1(light_connections: dict[int, set[int]]):
    grid = build_grid(light_connections)
    rows = len(grid)
    cols = len(grid[0])
    return grid[rows // 2][cols // 2]


def flip_horizontal(grid: list[list[int]]) -> list[list[int]]:
    """Mirror the grid left-to-right: [[1, 2], [3, 4]] -> [[2, 1], [4, 3]]."""
    return [row[::-1] for row in grid]


def rotate_90_clockwise(grid: list[list[int]]) -> list[list[int]]:
    """Rotate the grid 90 degrees clockwise: [[1, 2], [3, 4]] -> [[3, 1], [4, 2]]."""
    return [list(column) for column in zip(*grid[::-1], strict=True)]


def all_orientations(grid: list[list[int]]) -> list[list[list[int]]]:
    """Return all 8 possible orientations of a square grid (2 flips x 4 rotations)."""
    orientations: list[list[list[int]]] = []
    for base_grid in (grid, flip_horizontal(grid)):
        current = base_grid
        for _ in range(4):
            orientations.append(current)
            current = rotate_90_clockwise(current)
    return orientations


def find_light_positions(grid: list[list[int]], light_ids: set[int]) -> dict[int, Point]:
    """Return `(x=col, y=row)` positions in `grid` for every ID in `light_ids`."""
    positions: dict[int, Point] = {}
    for row_idx, row in enumerate(grid):
        for col_idx, light_id in enumerate(row):
            if light_id in light_ids:
                positions[light_id] = (col_idx, row_idx)
    return positions


def locate_light(
    grid: list[list[int]],
    anchors: dict[int, Point],
    target_id: int,
) -> Point:
    """Orient `grid` using known `anchors` and return the airfield `(x, y)` of `target_id`.

    Once the grid is rotated/flipped to face the right direction, every light in the
    grid shifts by the exact same constant `(shift_x, shift_y)`.

    With 3 non-collinear anchors (not in a straight line), exactly 1 orientation matches.
    """
    needed_ids = set(anchors) | {target_id}
    matching_targets: list[Point] = []

    for oriented_grid in all_orientations(grid):
        positions = find_light_positions(oriented_grid, needed_ids)

        # Compute the (shift_x, shift_y) each anchor would need in this orientation.
        required_shifts = {
            (anchor_x - positions[anchor_id][1], anchor_y - positions[anchor_id][0])
            for anchor_id, (anchor_x, anchor_y) in anchors.items()
        }
        if len(required_shifts) == 1:
            shift_x, shift_y = next(iter(required_shifts))
            target_row, target_col = positions[target_id]
            matching_targets.append((target_col + shift_x, target_row + shift_y))

    return matching_targets[0]


def part2(light_connections: dict[int, set[int]]) -> Point:
    anchors: dict[int, Point] = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    grid = build_grid(light_connections)
    return locate_light(grid, anchors, target_id=2026)


def main():
    input_str = read_day_file(6)
    light_connections = parse_light_connections(input_str)
    print(f"Individual lights: {len(light_connections)}")
    result_part1 = part1(light_connections)
    print(result_part1)
    result_part2 = part2(light_connections)
    print(result_part2)


if __name__ == "__main__":
    main()
