"""
--- Day 9: Peaceful Parlor ---

The Elves don't actually need a shipment of anything from this ice cream parlor. They just wanted to stop for ice cream.

You all head inside and start to order when the staff there politely inform you that their soft serve machine is currently broken. Seeing the look of dismay on the Elves' faces, you sigh and ask for a screwdriver.

The inside of the machine is a tangled mess of wires. You locate the mainboard and discover that something has damaged most of the traces! The side with all the components seems fine, so you make a quick sketch of the damaged side (your puzzle input).

The mainboard uses an unusual design; everything is aligned to a grid. Each position on the grid contains one of the following tiles:

    # is an obstruction; no traces can pass through this tile.
    . is a damaged trace. A trace clearly was supposed to be here, but you can't tell what shape it needs to be.
    | is a vertical trace. It connects to the tiles above and below it.
    - is a horizontal trace. It connects to its left and right.

The last four types of tiles are all corner-shaped traces:
    F connects to the tile below it and the tile to the right.
    7 connects to the tile below it and the tile to the left.
    L connects to the tile above it and the tile to the right.
    J connects to the tile above it and the tile to the left.

Every tile on this side of the mainboard is supposed to be either an obstruction or a trace; you just need to figure out what the damaged traces are supposed to be. Fortunately, if you can figure out the traces, the ice cream parlor has a PCB printer you can use to make a replacement mainboard.

You aren't sure why, but on this side of the mainboard, traces always seem to connect in exactly two directions. (There are no T-shaped junctions, for example.) With that knowledge, you should be able to work out what some of the damaged traces must be!

For example:

...#..
......
F...F.
L..7..
......
...#..

This mainboard has many damaged traces, but there are a few damaged traces that could only possibly be a single shape. For instance, the top left corner must be an F shape, since there is no trace above it or to its left:

F..#..
......
F...F.
L..7..
......
...#..

Similarly, the damaged trace just left of the topmost obstruction must be a 7 shape, since it can't connect to anything above it, nor can it connect to an obstruction:

F.7#..
......
F...F.
L..7..
......
...#..

Now, there is enough information to deduce the shape of the trace between those two: it must be a - shape, since there are already two adjacent traces connecting to it:

F-7#..
......
F...F.
L..7..
......
...#..

Continuing in this way, deduce the shape of as many of the damaged traces as you can. In this example, you would end up with this:

F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ

The Elves are worried about how long the new mainboard will take to print. Each trace requires a different number of microseconds to print:

| takes 2 microseconds to print.
- takes 3 microseconds to print.
F takes 5 microseconds to print.
7 takes 7 microseconds to print.
L takes 11 microseconds to print.
J takes 13 microseconds to print.
However, these are only the base print times; to find the actual print time of a tile, you need to multiply the base print time by the tile's position factor. The position factor starts at 1; it goes up by 1 for each tile between this tile and the top edge of the board, and it goes up by 1000 for each tile between this tile and the left edge of the board.

So, the print time of a tile in the top-left corner would be multiplied by a position factor of 1 (1 + 0 + 0), whereas the print time of a tile in the bottom-right corner of a board which is 26 tiles tall and 3 tiles wide would be multiplied by a position factor of 2026 (1 + 25 + 2000). (If that bottom-right tile were a J shape, it would take a total of 26338 microseconds (13 * 2026) to print that one trace.)

You can estimate how long the new mainboard will take to print by adding up the print time of all of the traces you know about so far. (Don't add any time for obstructions or for damaged traces that you can't deduce the shape of.) In the above example, counting the undamaged traces and the traces that you can deduce must be a specific shape, the total print time would be 290521 microseconds.

This tiny mainboard would take 50104 microseconds to print:

F-7
|#|
L-J
This larger mainboard has a lot of damaged traces:

..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........

After deducing the shapes of as many traces as possible, this resulting mainboard would take 1853455 microseconds to print:

F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J

Deduce the shapes of as many damaged traces as you can on the soft serve machine's mainboard. How many microseconds would it take to print a partially-repaired mainboard with as many traces as you can deduce?

--- Part Two ---

It still isn't clear where the remaining damaged traces need to go, so you analyze the components on the other side of the mainboard. After some careful scrutiny (and accidentally poking yourself at least once with a particularly sharp bit of wire), you determine that the machine will only function if every trace on the board forms a single connected circuit.

You'll need to deduce the shape of every damaged trace on the board so that all of the traces form a single giant closed loop. Consider again where the first example from above left off:

F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ

You can repair the rest of the damaged traces to make a single closed loop like this:

F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ

Printing the above mainboard would take 662985 microseconds.

The larger example mainboard from above can be repaired like this:

F7F-7F7F-7
|||FJ||L7|
||||FJL-J|
|LJLJF---J
L--7#L---7
F--JF-7F7|
|F7#L7||||
|||F7|LJLJ
|||||L---7
LJLJL----J

This larger mainboard would take 2663193 microseconds to print.

Figure out how to fully repair every damaged trace in the soft serve machine's mainboard. How many microseconds would it take to print?

"""

from advent_of_code_2026.utils import read_day_file


def parse_grid(input_str: str) -> list[list[str]]:
    return [[trace for trace in line] for line in input_str.strip().splitlines()]


def position_factor(pos: tuple[int, int]) -> int:
    return 1 + pos[0] + 1000 * pos[1]


def print_time(trace: str, pos: tuple[int, int]) -> int:
    base_print_time = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }
    return base_print_time[trace] * position_factor(pos)


Pos = tuple[int, int]

TILE_BY_DIRECTIONS: dict[frozenset[str], str] = {
    frozenset({"U", "D"}): "|",
    frozenset({"L", "R"}): "-",
    frozenset({"D", "R"}): "F",
    frozenset({"D", "L"}): "7",
    frozenset({"U", "R"}): "L",
    frozenset({"U", "L"}): "J",
}

DIRECTIONS_BY_TILE: dict[str, frozenset[str]] = {
    tile: dirs for dirs, tile in TILE_BY_DIRECTIONS.items()
}

DIRECTION_DELTAS: dict[str, tuple[int, int]] = {
    "U": (-1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1),
}

OPPOSITE_DIRECTION: dict[str, str] = {"U": "D", "D": "U", "L": "R", "R": "L"}


class DisjointSet:
    """Tracks connected trace chains so Part 2 avoids closing premature small loops."""

    def __init__(self, items: list[Pos]) -> None:
        self.parent: dict[Pos, Pos] = {item: item for item in items}
        self.size: dict[Pos, int] = {item: 1 for item in items}
        self.total = len(items)
        self.groups = len(items)

    def find(self, x: Pos) -> Pos:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: Pos, b: Pos) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.groups -= 1

    def same_small_group(self, a: Pos, b: Pos) -> bool:
        root = self.find(a)
        return root == self.find(b) and self.size[root] < self.total


def find_replacement(pos: Pos, grid: list[list[str]], ds: DisjointSet | None = None) -> str | None:
    row, col = pos
    required: set[str] = set()
    possible: set[str] = set()
    for direction, (dr, dc) in DIRECTION_DELTAS.items():
        nr, nc = row + dr, col + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]):
            neighbor = grid[nr][nc]
            if OPPOSITE_DIRECTION[direction] in DIRECTIONS_BY_TILE.get(neighbor, ()):
                required.add(direction)
                possible.add(direction)
            elif neighbor == "." and (ds is None or not ds.same_small_group(pos, (nr, nc))):
                possible.add(direction)

    # Every trace has degree 2, so a cell is uniquely forced when either
    # 2 neighbors already connect into it or only 2 directions remain possible.
    if len(required) == 2:
        return TILE_BY_DIRECTIONS[frozenset(required)]
    if len(possible) == 2:
        return TILE_BY_DIRECTIONS[frozenset(possible)]
    return None


def board_print_cost(grid: list[list[str]]) -> int:
    return sum(
        print_time(grid[row][col], (row, col))
        for row in range(len(grid))
        for col in range(len(grid[row]))
        if grid[row][col] not in {".", "#"}
    )


def repair_board_cost(grid: list[list[str]]) -> int:
    modified = True
    while modified:
        modified = False
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == ".":
                    replacement = find_replacement((row, col), grid)
                    if replacement is not None:
                        grid[row][col] = replacement
                        modified = True

    return board_print_cost(grid)


def repair_full_board_cost(grid: list[list[str]]) -> int:
    traces = [(r, c) for r, row in enumerate(grid) for c, cell in enumerate(row) if cell != "#"]
    ds = DisjointSet(traces)

    def connect(pos: Pos) -> None:
        row, col = pos
        for direction in DIRECTIONS_BY_TILE[grid[row][col]]:
            dr, dc = DIRECTION_DELTAS[direction]
            ds.union(pos, (row + dr, col + dc))

    for pos in traces:
        if grid[pos[0]][pos[1]] != ".":
            connect(pos)

    modified = True
    while modified:
        modified = False
        for pos in traces:
            row, col = pos
            if grid[row][col] == ".":
                replacement = find_replacement(pos, grid, ds)
                if replacement is not None:
                    grid[row][col] = replacement
                    connect(pos)
                    modified = True

    return board_print_cost(grid)


def main() -> None:
    input_str = read_day_file(9)
    grid = parse_grid(input_str)
    result_part_1 = repair_board_cost(grid)
    result_part_2 = repair_full_board_cost(grid)

    print(result_part_1)
    print(result_part_2)


if __name__ == "__main__":
    main()
