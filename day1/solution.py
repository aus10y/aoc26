from collections import Counter
from functools import reduce
from typing import Iterable


def parse(file) -> Iterable[int]:
    for value in file:
        if not value:
            continue
        yield int(value)


if __name__ == "__main__":
    with open("input.txt", 'r') as f:
        counter = Counter(parse(f))

    # Part 1
    # Determine the product of the three most common IDs.
    solution_1 = reduce(
        lambda x, y: x * y,
        (t[0] for t in counter.most_common(3))
    )

    print(f"Part 1 solution: {solution_1}")

    # Part 2
    # Determine the product of the three least common IDs.
    solution_2 = reduce(
        lambda x, y: x * y,
        (t[0] for t in counter.most_common()[:-4:-1])
    )

    print(f"Part 2 solution: {solution_2}")
