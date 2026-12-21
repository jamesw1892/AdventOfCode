from sys import argv


def shortest_instructions(barcode: str) -> int:
    """
    Given a barcode (a sequence of colours and question marks),
    return the shortest length of an instruction that can be repeated to
    generate it. Question marks can be anything.
    """

    # Try every possible length and try to work out what instructions
    # could work with this length
    for length in range(1, len(barcode)):

        # For each position in the instructions we are trying to devise,
        # collect all unique colours (but not question marks) from the
        # barcode that must satisfy that instruction position
        positions: list[set[str]] = [set() for _ in range(length)]
        for index, colour in enumerate(barcode):
            if colour == "?":
                continue
            positions[index % length].add(colour)

        # If the number of different colours (excluding question marks)
        # in a particular position is at most 1 then instructions with
        # that colour (if 1) or any colour (if 0) in that position works
        if all(len(position) <= 1 for position in positions):
            return length

    # If haven't returned early then we can always just give the barcode
    # with anything in place for question marks
    return len(barcode)

def run_part1(filename: str) -> None:
    total: int = 0
    with open(filename) as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            total += shortest_instructions(line)
    print(total)

def run_part2(filename: str) -> None:
    with open(filename) as f:
        barcode: str = f.read().replace("\n", "")
    print(shortest_instructions(barcode))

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
