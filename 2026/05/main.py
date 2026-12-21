from itertools import product
import logging
from sys import argv


logging.basicConfig(level=logging.WARNING)
logger: logging.Logger = logging.getLogger(__name__)


def operate(button: str, accumulator: str) -> str:
    """
    Return the given accumulator after changing it according to the given button
    """

    # [bksp]
    if button == "bksp":
        accumulator = accumulator[:-1]
        if accumulator == "":
            accumulator = "0"

    # [oct]
    elif button == "oct":
        accumulator = oct(int(accumulator))[2:]  # remove '0o' prefix

    # [A->B]
    elif "->" in button:
        before, after = button.split("->")
        accumulator = accumulator.replace(before, after)

    # [*A]
    elif button.startswith("*"):
        accumulator = str(int(accumulator) * int(button[1:]))

    # [/A]
    elif button.startswith("/"):
        accumulator = str(int(accumulator) // int(button[1:]))

    # [A]
    elif accumulator == "0":
        accumulator = button
    else:
        accumulator += button

    return accumulator


def run_part1(filename: str) -> None:

    with open(filename) as f:
        available_buttons: list[str] = f.read().strip().replace("[", "").replace("]", "").split()

    obtainable_numbers: set[int] = {0}
    for buttons_order in product(available_buttons, repeat=3):
        logger.debug("Testing buttons %s", buttons_order)
        accumulator: str = "0"
        for button in buttons_order:

            accumulator = operate(button, accumulator)

            logger.debug("Button [%s] gives %s", button, accumulator)

            # Add after every single button press, not just after all three
            # since it's UP TO 3 button presses
            obtainable_numbers.add(int(accumulator))

    logger.info("Obtainable numbers: %s", obtainable_numbers)

    print(sum(obtainable_numbers))


def run_part2(filename: str) -> None:

    # It can't just be the number of buttons because we could have the same
    # button multiple times. It's very inefficient to keep going up so we need
    # to find a smarter way. If an instruction would overflow then we know we
    # don't need to try using it again. If an instruction like division has
    # reached 0 then we know there's no point using division again. If the
    # thing to replace isn't on the display then we don't need to consider this.
    # We need a smarter tree-search perhaps. And as it's an unlimited number,
    # if we ever get to the same number, we can use that sub-result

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
