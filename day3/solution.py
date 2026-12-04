from typing import Iterable


def parse(file) -> list[list[bool]]:
    forest = []
    for line in file:
        forest.append([c == "#" for c in line[:-1]])    # [:-1] to skip the newline
    return forest


def get_dimensions(forest: list[list[bool]]) -> tuple[int, int]:
    return (len(forest[0]), len(forest))


def square_coordinates(x: int, y: int, x_dim: int, y_dim: int) -> Iterable[tuple[tuple[int, int], tuple[int, int], tuple[int, int], tuple[int, int]]]:
    max_side_length = min(x_dim - x, y_dim - y)
    for side_length in range(1, max_side_length):
        yield (
            (x, y),
            (x + side_length, y),
            (x, y + side_length),
            (x + side_length, y + side_length),
        )


def access(forest: list[list[bool]], x: int, y: int) -> bool:
    return forest[y][x]


def count_trees(forest: list[list[bool]]) -> int:
    squares = 0

    x_dim, y_dim = get_dimensions(forest)

    # Iterate "down" along the y-axis
    for i, row in enumerate(forest):
        # Iterate along the x-axis
        for j in range(x_dim):
            for corners in square_coordinates(j, i, x_dim, y_dim):
                is_square = all(access(forest, *coords) for coords in corners)
                if is_square:
                    squares += 1

    return squares


if __name__ == "__main__":
    with open('input.txt', 'r') as f:
        forest = parse(f)

    # Part 1
    num_trees = count_trees(forest)
    print(f"Day 3 Part 1: {num_trees} trees")
