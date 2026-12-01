from collections import Counter
from collections.abc import Iterable
import math
from sys import argv


def count_ints_from_file(filename: str) -> Counter[int]:
    ids: list[int] = []
    with open(filename) as f:
        for line in f:
            ids.append(int(line.strip()))
    return Counter(ids)


def run_part1(filename: str) -> None:
    counter: Counter[int] = count_ints_from_file(filename)
    most_common_three: Iterable[int] = map(lambda pair: pair[0], counter.most_common(3))
    print(math.prod(most_common_three))


def run_part2(filename: str) -> None:
    counter: Counter[int] = count_ints_from_file(filename)
    least_common_three: Iterable[int] = map(lambda pair: pair[0], counter.most_common()[-3:])
    print(math.prod(least_common_three))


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
