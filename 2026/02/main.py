from sys import argv


LETTERS: str = "roygbv"


def read_instructions(filename: str) -> str:
    with open(filename) as f:
        return f.read().strip()


def calc_distance(current_index: int, waypoint_index: int) -> int:
    """
    This is the number of steps around the LETTERS clock to get from the
    current to the waypoint. Except if they're the same then this is 0 so
    we must go all the way around
    """
    distance: int = (waypoint_index - current_index) % len(LETTERS)
    if distance == 0:
        distance = len(LETTERS)
    return distance


def run_part1(filename: str) -> None:
    instructions: str = read_instructions(filename)

    # Use the index of the letter in the LETTERS string to manage positions
    current_index: int = 0
    total_distance: int = 0
    for waypoint in instructions:
        waypoint_index: int = LETTERS.index(waypoint)
        total_distance += calc_distance(current_index, waypoint_index)
        current_index = waypoint_index

    print(total_distance)


def run_part2(filename: str) -> None:
    instructions: str = read_instructions(filename)

    # best to go through LETTERS in reverse order to get greatest distance
    # but we must start with red and still need to track the previous one
    # because there may not be every letter in the input
    current_index: int = 0
    total_distance: int = 0
    for letter in LETTERS[0] + LETTERS[1:][::-1]:

        num_letter: int = instructions.count(letter)
        if num_letter == 0:
            continue

        waypoint_index: int = LETTERS.index(letter)

        # Add the distance from the previous waypoint to this waypoint and all
        # the distances from this waypoint to the next one of the same waypoint
        # which is the maximum distance times (num of that waypoint - 1)
        total_distance += calc_distance(current_index, waypoint_index) + \
            calc_distance(waypoint_index, waypoint_index) * (num_letter - 1)

        current_index = waypoint_index

    print(total_distance)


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
