import logging
from sys import argv

from grid import Grid

logging.basicConfig(level=logging.INFO, format="%(message)s")

logger: logging.Logger = logging.getLogger(__name__)


def log_square(height: int, width: int, corners: list[tuple[int, int]]) -> None:

    msg: str = ""
    for y in range(height):
        for x in range(width):
            msg += "#" if (y, x) in corners else "."
        msg += "\n"

    logger.debug(msg)


def run_part1(filename: str) -> None:
    grid: Grid = Grid(filename)

    num_squares: int = 0
    for top_y in range(grid.height):
        for left_x in range(grid.width):
            top_left: str = grid.grid[top_y][left_x]
            if top_left != "#":
                continue
            max_length: int = min(grid.height - top_y, grid.width - left_x)
            for length in range(2, max_length + 1):
                right_x: int = left_x + length - 1
                bottom_y: int = top_y + length - 1
                top_right: str = grid.grid[top_y][right_x]
                bottom_left: str = grid.grid[bottom_y][left_x]
                bottom_right: str = grid.grid[bottom_y][right_x]
                if top_right == bottom_left == bottom_right == "#":
                    num_squares += 1
                    log_square(grid.height, grid.width, corners=[
                        (top_y, left_x),
                        (top_y, right_x),
                        (bottom_y, left_x),
                        (bottom_y, right_x),
                    ])

    print(num_squares)


def run_part2(filename: str) -> None:
    grid: Grid = Grid(filename)

    def check(y: int, x: int) -> bool:
        return grid.are_coordinates_on_grid(y, x) and grid.grid[y][x] == "#"

    num_squares: int = 0
    for top_left_y in range(grid.height):
        for top_left_x in range(grid.width):
            top_left: str = grid.grid[top_left_y][top_left_x]
            if top_left != "#":
                continue
            max_right_y: int = grid.height - top_left_y - 1
            for right_y in range(0, max_right_y + 1):
                max_right_x: int = grid.width - top_left_x - 1
                for right_x in range(1, max_right_x + 1):

                    top_right_y: int = top_left_y + right_y
                    top_right_x: int = top_left_x + right_x
                    if not check(top_right_y, top_right_x):
                        continue

                    bottom_right_y: int = top_right_y + right_x
                    bottom_right_x: int = top_right_x - right_y
                    if not check(bottom_right_y, bottom_right_x):
                        continue

                    bottom_left_y: int = top_left_y + right_x
                    bottom_left_x: int = top_left_x - right_y
                    if not check(bottom_left_y, bottom_left_x):
                        continue

                    num_squares += 1

                    log_square(grid.height, grid.width, corners=[
                        (top_left_y, top_left_x),
                        (top_right_y, top_right_x),
                        (bottom_left_y, bottom_left_x),
                        (bottom_right_y, bottom_right_x),
                    ])

    print(num_squares)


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
