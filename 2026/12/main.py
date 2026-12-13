"""
This solution assumes that building up the solutions by only retaining the
shortest path from each compass point to each other compass point will always
yield the shortest path overall. I.e. that it's never the case that it's best to
choose a longer path in one sub-problem in order to get a shorter path overall.
I haven't thought hard enough about how to prove or disprove this.
"""

from collections.abc import Iterator
import logging
import re
from sys import argv

logging.basicConfig(level=logging.INFO)
logger: logging.Logger = logging.getLogger(__name__)

START_TITLE: str = "T"


class Grid:
    """
    Store a 2D grid of characters and provide common operations on them.

    We always use y first because it is used first when indexing.
    """

    def __init__(self, string: str):
        """
        Create the grid by reading the given string. Assume each line
        is a row of the grid and each character is a cell on each row.
        """
        self.grid: list[list[str]] = [[char for char in line] for line in string.strip().split("\n")]
        self.height: int = len(self.grid)
        self.width: int = len(self.grid[0])
        assert all(self.width == len(self.grid[y]) for y in range(1, self.height)), "Grid not a rectangle"

    def at(self, pos: tuple[int, int]) -> str:
        return self.grid[pos[0]][pos[1]]

    def are_coordinates_on_grid(self, y: int, x: int) -> bool:
        """
        Return whether the given coordinates are on the grid (within bounds).
        """

        return 0 <= y < self.height and 0 <= x < self.width

    def neighbour_indices_4(self, y: int, x: int) -> list[tuple[int, int]]:
        """
        Return a list of the indices of the neighbours (orthogonally adjacent -
        the cells up, down, left, and right) of the cell with given coordinates.
        The result is a list of up to 4 elements (fewer if the given coordinates
        are on the edge of the grid) where each element is a tuple (y, x).
        """

        indices: list[tuple[int, int]] = [(y-1, x), (y, x-1), (y+1, x), (y, x+1)]
        return list(filter(lambda coords: self.are_coordinates_on_grid(coords[0], coords[1]), indices))


    def in_direction(self, y: int, x: int, compass_direction: str) -> tuple[int, int] | None:
        """
        Given a compass point in "NESW", return the position in that direction
        from pos if such a position is on the grid, otherwise None.
        """
        poses: dict[str, tuple[int, int]] = {
            "N": (y-1, x),
            "W": (y, x-1),
            "S": (y+1, x),
            "E": (y, x+1),
        }
        if compass_direction not in poses:
            raise ValueError(f"Invalid compass point '%s'", compass_direction)

        pos: tuple[int, int] = poses[compass_direction]

        if self.are_coordinates_on_grid(*pos):
            return pos

        return None

def invert_compass(compass: str) -> str:
    inverses: dict[str, str] = {
        "N": "S",
        "S": "N",
        "W": "E",
        "E": "W",
    }
    if compass not in inverses:
        raise ValueError(f"Invalid compass point '%s'", compass)
    return inverses[compass]


class RecursiveRoom(Grid):

    def explore(self, start_compass: str, incoming_compass: str, pos: tuple[int, int], seen: set[tuple[int, int]], mundane_shortest_paths: dict[str, dict[str, dict[str, int]]]) -> dict[str, int]:

        y, x = pos
        title: str = self.at(pos)
        logger.debug("Exploring recursive room %s from %s, seen %s", title, pos, seen)

        # The current recursive room we're exploring, has exists at these
        # directions with these corresponding shortest paths
        shortest_paths_from_here: dict[str, int] = mundane_shortest_paths[title][incoming_compass]

        results: dict[str, int] = dict()

        for outgoing_compass, distance in shortest_paths_from_here.items():
            next_pos: tuple[int, int] | None = self.in_direction(y, x, outgoing_compass)
            if next_pos is None:

                # If we have exited the same side we came in then we don't care
                if outgoing_compass == start_compass:
                    continue

                # Otherwise we mark this as a base case
                result: dict[str, int] = {outgoing_compass: distance}

            # if we haven't exited, we make the recursive call and add this
            # distance + 1 to all results (+1 for going between rooms)
            else:
                result: dict[str, int] = self.explore(
                    start_compass,
                    invert_compass(outgoing_compass),
                    next_pos,
                    seen | {pos},
                    mundane_shortest_paths,
                )
                for k in result:
                    result[k] += distance + 1

            # Merge results by taking min
            for k, v in result.items():
                if k in results:
                    results[k] = min(results[k], v)
                else:
                    results[k] = v

        return results

    def solve(self, mundane_shortest_paths: dict[str, dict[str, dict[str, int]]]):
        """
        Given the shortest paths possible for each mundane room (dict with key
        for each mundane room's title and value equal to the shortest paths in
        it - str start compass point -> str end compass point -> int shortest)
        """

        for x in range(self.height):
            west_results: dict[str, int] = self.explore("W", "W", (0, x), set(), mundane_shortest_paths)
            east_results: dict[str, int] = self.explore("E", "E", (self.width - 1, x), set(), mundane_shortest_paths)

        for y in range(self.width):
            north_results: dict[str, int] = self.explore("N", "N", (y, 0), set(), mundane_shortest_paths)
            south_results: dict[str, int] = self.explore("S", "S", (y, self.height - 1), set(), mundane_shortest_paths)

        # !! How do you know which exit got you the shortest path? They might not line up?!

        return None


class MundaneRoom(Grid):

    def explore(self, pos: tuple[int, int], seen: set[tuple[int, int]]) -> dict[str, int]:
        """
        Return a dictionary with keys N/E/S/W to indicate at which compass
        point an edge was found and the smallest number of steps it took to
        get there.
        """

        logger.debug("Exploring pos %s, seen %s", pos, seen)

        # we put pos in seen for the first position only so we don't run
        # this edge check so we don't end immediately
        y, x = pos
        if pos not in seen:

            # If on an edge, return which one and the number of steps it took to reach
            if x == 0:
                logger.debug("Found W edge, path len=%d", len(seen))
                return {"W": len(seen)}
            if y == 0:
                logger.debug("Found N edge, path len=%d", len(seen))
                return {"N": len(seen)}
            if x == self.width - 1:
                logger.debug("Found E edge, path len=%d", len(seen))
                return {"E": len(seen)}
            if y == self.height - 1:
                logger.debug("Found S edge, path len=%d", len(seen))
                return {"S": len(seen)}

        results: dict[str, int] = dict()

        # Find the adjacent positions that we haven't already seen and
        # aren't walls and explore them
        for adj_pos in self.neighbour_indices_4(y, x):
            if self.at(adj_pos) == "#":
                continue
            if adj_pos in seen:
                continue

            result: dict[str, int] = self.explore(adj_pos, seen | {pos})
            for k, v in result.items():
                if k in results:
                    results[k] = min(results[k], v)
                else:
                    results[k] = v

        return results

    def calc_shortest_paths(self) -> dict[str, dict[str, int]]:
        """
        Return a dictionary with a key for every compass point N/S/E/W where the
        corresponding values are also dictionaries. If it's possible to get from
        the first compass point, s, to another compass point, e, then the inner
        dictionary has key e and the corresponding value is the shortest number
        of steps required to get from s to e.
        """

        # Figure out for each compass point, the position of the entrance/exit
        openings: dict[str, tuple[int, int]] = dict()
        for x in range(self.width):
            if self.grid[0][x] == ".":
                openings["N"] = (0, x)
            if self.grid[self.height - 1][x] == ".":
                openings["S"] = (self.height - 1, x)
        for y in range(self.height):
            if self.grid[y][0] == ".":
                openings["W"] = (y, 0)
            if self.grid[y][self.width - 1] == ".":
                openings["E"] = (y, self.width - 1)

        logger.info("Openings: %s", openings)

        shortest_paths: dict[str, dict[str, int]] = dict()
        for start_compass, start_pos in openings.items():
            logger.debug("Exploring from %s edge at %s", start_compass, start_pos)
            results: dict[str, int] = self.explore(start_pos, {start_pos})
            shortest_paths[start_compass] = results

        logger.info("Shortest paths: %s", shortest_paths)
        return shortest_paths


def read_rooms(filename: str) -> dict[str, tuple[RecursiveRoom, MundaneRoom]]:

    recursive_pattern: str = r"(\w+\n)+"
    mundane_pattern: str = r"([#\.]+\n)+"
    regex: re.Pattern[str] = re.compile(fr"Room \"(?P<title>\w)\":\n\n(?P<recursive>{recursive_pattern})\n(?P<mundane>{mundane_pattern})")

    with open(filename) as f:
        matches: Iterator[re.Match[str]] = regex.finditer(f.read())

    rooms: dict[str, tuple[RecursiveRoom, MundaneRoom]] = dict()

    for match in matches:
        title: str = match.group("title")
        recursive_room: RecursiveRoom = RecursiveRoom(match.group("recursive"))
        mundane_room: MundaneRoom = MundaneRoom(match.group("mundane"))
        rooms[title] = (recursive_room, mundane_room)

    logger.info("Read %d rooms", len(rooms))

    return rooms


def run_part1(filename: str) -> None:
    rooms: dict[str, tuple[RecursiveRoom, MundaneRoom]] = read_rooms(filename)

    for title, rooms_tuple in rooms.items():
        recursive_room, mundane_room = rooms_tuple
        logger.info("Mundane room grid for %s: %s", title, mundane_room.grid)
        mundane_room.calc_shortest_paths()


def run_part2(filename: str) -> None:
    pass


def main() -> None:
    part: str = argv[1] if len(argv) > 1 else "part1"
    filename: str = argv[2] if len(argv) > 2 else "input.txt"
    if part == "part1":
        run_part1(filename)
    elif part == "part2":
        run_part2(filename)
    else:
        raise Exception("Unknown part")


if __name__ == "__main__":
    main()
