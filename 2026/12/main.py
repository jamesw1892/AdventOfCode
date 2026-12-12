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


class RecursiveRoom:
    def __init__(self, string: str) -> None:
        self.string: str = string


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
