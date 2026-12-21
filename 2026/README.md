# Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026). This is my eighth year and I don't yet know how many I will complete or what languages I will use.

| Day | Part 1 | Part 2 | Language | Comments |
|-----|--------|--------|----------|----------|
|  1  | ✅     | ✅     | Python   |          |
|  2  | ✅     | ✅     | Python   | Nice modular arithmetic problem in disguise |
|  3  | ✅     | ✅     | Python   | Tricky grid problem |
|  4  | ✅     | ✅     | Python   | Nice problem. I *think* this is the most efficient solution - I don't think you can improve upon trying every possible length of instructions. |
|  5  | ✅     | ❌     | Python   | Part 1 is just itertools.product(repeat=3) but part 2 can be infinite, not just max out at the number of buttons (and even that would be too slow) so we need a more efficient solution. |
|  6  |  |  |  |  |
|  7  |  |  |  |  |
|  8  |  |  |  |  |
|  9  |  |  |  |  |
| 10  |  |  |  |  |
| 11  |  |  |  |  |
| 12  | ❌     |       | Python   | Solved the mundane room mazes. Implemented a solution to solve recursive room mazes but it doesn't record which exit was used and I think we need to record this otherwise we don't know if they line up - store all combinations of entrances and exits and adjust with linear equation as recurse? |
