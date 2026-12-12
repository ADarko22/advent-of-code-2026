"""
--- Day 10: Icy Expanse ---

The train comes to rest alongside a large frozen lake. The thick layer of ice makes the lakebed an ideal location for harvesting time crystals, which are absolutely critical for... actually, nobody seems to know what they're for. But you apparently need a lot of them.

The time crystals are harvested by groups of robots; to prevent interference, each group of robots is isolated from the others. Before time crystals can be safely collected from a particular group of robots, all of the robots need to be simultaneously safe in specially-shielded shelters.

Each robot's area is mildly labyrinthian; after hearing stories of your adventures on Neptune, the Elves have asked if you can help navigate the robots to safety. They would like to minimize the amount of time that the delicate harvesting operations are disrupted.

Fortunately, the Elves already have a complete map of the region managed by each group of robots (your puzzle input). Regions are separated by blank lines; each region consists of paths (.), crystals (#), robots (@), and shelters (S). (Robots are shown in their starting position; each robot starts on a path tile.) For example:

###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
As many times as you need to, you can send any single robot an instruction to move up, down, left, or right. For each region, you need to determine the fewest instructions required to move all robots onto a shelter. Robots may only occupy paths or shelters; they will never move onto crystals, as doing so would disrupt them. Two robots may not simultaneously occupy the same path or shelter.

Consider the first region in the above example:

###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################
This region contains three robots and three shelters. The fewest instructions required to place all three robots in separate shelters is 28; one way to do this is:

The leftmost robot can move to a shelter in 8 instructions: DDDDRRRR
The middle robot can move to a shelter in 8 instructions: RRRRDDDD
The last robot can move to a shelter in 12 instructions: DDDDRRUURRDD
The second region contains four robots. The fewest instructions required to place all four robots in shelters is 36.

The third region contains three robots. The fewest instructions required to place all three robots in shelters is 48.

Due to issues with signal interference, the Elves need to know what you get if you multiply together the minimum instructions required for each region. In this example, this product is 28 * 36 * 48 = 48384.

For each region, determine the minimum number of instructions required to move every robot in that region into its own shelter. What do you get if you multiply these values together?

--- Part Two ---

Unfortunately, transmitting the instruction sequences you've proposed would generate too much interference and risk destabilizing the time crystals.

There is an alternative that could reduce the amount of transmitted data, but it's experimental and harder to use: broadcast mode.

In broadcast mode, you can no longer send instructions to a single robot. Instead, you can only send an instruction to all robots in a group. So, if you send a group an instruction to move right, every robot in the group will move right if it is able to do so (and will otherwise do nothing).

For each group, you need to find the minimum number of instructions required so that every robot is in a shelter at the same time. Robots don't all need to enter the shelter at the same time; robots can wait in shelters while other robots in the group finish their journey. However, robots still follow instructions while in a shelter; if a robot is in a shelter but receives an instruction it can follow, it will leave the shelter, and will need to be instructed to return to it.

Using broadcast mode, the group of robots in the first region of the above example can be moved into shelters after only 21 instructions. One way to achieve this is via RRRRDLLLLDDDDRRUURRDD:

Initial state:
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 1 (right):
###################
#@#...#.@...#.@...#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 2 (right):
###################
#@#...#..@..#..@..#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 3 (right):
###################
#@#...#...@.#...@.#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 4 (right):
###################
#@#...#....@#....@#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 5 (down):
###################
#.#...#.....#....@#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 6 (left):
###################
#.#...#.....#...@.#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 7 (left):
###################
#.#...#.....#..@..#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 8 (left):
###################
#.#...#.....#.@...#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 9 (left):
###################
#.#...#.....#@....#
#@#.#.#.###@#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 10 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#@#####
#@..#.#.#.#@#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

After instruction 11 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#@#...#
#@#####.#.#@#.#.#.#
#....S#...#S#...#S#
###################

After instruction 12 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#@#.#.#
#@...S#...#@#...#S#
###################

After instruction 13 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#@...S#...#@#@..#S#
###################

After instruction 14 (right):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#.@..S#...#@#.@.#S#
###################

After instruction 15 (right):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#..@.S#...#@#..@#S#
###################

After instruction 16 (up):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#@#.#@#.#
#..@.S#...#S#...#S#
###################

After instruction 17 (up):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#@#.#@..#
#.#####.#.#.#.#.#.#
#..@.S#...#S#...#S#
###################

After instruction 18 (right):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#@#.#.@.#
#.#####.#.#.#.#.#.#
#...@S#...#S#...#S#
###################

After instruction 19 (right):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#@#.#..@#
#.#####.#.#.#.#.#.#
#....@#...#S#...#S#
###################

After instruction 20 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#@#.#.#@#
#....@#...#S#...#S#
###################

After instruction 21 (down):
###################
#.#...#.....#.....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....@#...#@#...#@#
###################
In the second region of the example, the fewest instructions required to place all four robots in shelters is 16; one way to do this is by broadcasting the instruction sequence DDRRRRDDLLDRDRRR.

In the third region of the example, the fewest instructions required to place all three robots in shelters is 34; one way to do this is by broadcasting the instruction sequence RRRLDLLDDDDRRDDRRRRUULLLUURRRRDDDD.

Using broadcast mode, for each region, determine the minimum number of instructions required to move every robot in that region into its own shelter. What do you get if you multiply these values together?
"""
import heapq
from collections import deque
from dataclasses import dataclass
from itertools import count

from advent_of_code_2026.utils import read_day_file


def parse_regions(input_str) -> list[list[str]]:
    blocks: list[str] = input_str.split("\n\n")
    grids = [block.strip().splitlines() for block in blocks]
    return grids


type Pos = tuple[int, int]


def bfs_to_shelters(region: list[str]) -> dict[Pos, int]:
    """Returns a map with the BFS distance from each walkable position to the reachable Shelter."""
    r_len = len(region)
    c_len = len(region[0])
    shelters = find_in_region(region, "S")
    distances: dict[Pos, int] = {shelter: 0 for shelter in shelters}
    to_visit_queue: deque[tuple[Pos, int]] = deque([(shelter_pos, 0) for shelter_pos in shelters])

    while to_visit_queue:
        shelter_pos, distance = to_visit_queue.popleft()

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            r = shelter_pos[0] + dr
            c = shelter_pos[1] + dc

            if 0 <= r < r_len and 0 <= c < c_len and (r, c) not in distances.keys() and region[r][c] != "#":
                distances[(r, c)] = distance + 1
                to_visit_queue.appendleft(((r, c), distance + 1))
    return distances


def find_in_region(region: list[str], symbol: str) -> list[Pos]:
    """Returns all robots in a region"""
    r_len = len(region)
    c_len = len(region[0])
    return list[Pos]((r, c) for r in range(r_len) for c in range(c_len) if region[r][c] == symbol)


def instructions_in_region(region: list[str]) -> int:
    """Returns the number of INDIVIDUAL instructions to move every robot into its own shelter."""
    robots = find_in_region(region, "@")
    distances_to_shelters = bfs_to_shelters(region)
    return sum(distances_to_shelters[robot] for robot in robots)


def part1(regions: list[list[str]]) -> int:
    instructions_product = 1
    for region in regions:
        region_instructions = instructions_in_region(region)
        instructions_product *= region_instructions
    return instructions_product


@dataclass(frozen=True)
class Robots:
    positions: tuple[Pos]


def bfs_broadcast_robots_to_shelters(region: list[str]) -> int:
    """ BFS simultaneous on all the robots in a region. Returns the length of the path.

    It implements the A* algorithm, which is a BFS that uses a Priority Queue where the robot positions
    are sorted based on the function f, which relies on the heuristic to select the path most likely to
    reach the shelter with the minimum cost. The heuristic selects the distance of the robots with the
    maximum distance from its shelter.
    """
    distances_to_shelters = bfs_to_shelters(region)

    def heuristic(rbts: Robots) -> int:
        return max(distances_to_shelters[p] for p in rbts.positions)

    def f(cst: int, rbts: Robots) -> int:
        return cst + heuristic(rbts)

    robots = find_in_region(region, "@")
    initial_robots = Robots(tuple(robots))

    counter = count()
    # priority, cost, counter, robots positions -> counter is the tie-breaker
    to_visit_queue: list[tuple[int, int, int, Robots]] = [(f(0, initial_robots), 0, next(counter), initial_robots)]
    marked: set[Robots] = {initial_robots}

    while to_visit_queue:
        prio, cost, _, robots = heapq.heappop(to_visit_queue)

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            n_paths: list[Pos] = []

            for robot_pos in robots.positions:
                r, c = robot_pos
                nr = r + dr
                nc = c + dc
                # move or don't move
                if 0 <= nr < len(region) and 0 <= nc < len(region[0]) and region[nr][nc] != "#":
                    n_paths.append((nr, nc))
                else:
                    n_paths.append((r, c))

            if all(region[r][c] == 'S' for r, c in n_paths):
                return cost + 1

            n_robots = Robots(tuple(n_paths))

            if n_robots not in marked:
                heapq.heappush(to_visit_queue, (f(cost + 1, n_robots), cost + 1, next(counter), n_robots))
                marked.add(n_robots)

    raise ValueError("No Broadcast solution found!")


def part2(regions: list[list[str]]) -> int:
    instructions_product = 1
    for region in regions:
        region_broadcast_instruction_len = bfs_broadcast_robots_to_shelters(region)
        instructions_product *= region_broadcast_instruction_len
    return instructions_product


def main():
    input_str = read_day_file(10)
    regions = parse_regions(input_str)
    result_part1 = part1(regions)
    print(result_part1)
    result_part2 = part2(regions)
    print(result_part2)


if __name__ == "__main__":
    main()
