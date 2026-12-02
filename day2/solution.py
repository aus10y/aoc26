from collections import Counter


Red = 0
Orange = 1
Yellow = 2
Green = 3
Blue = 4
Violet = 5


def color_to_value(c: str) -> int:
    match c:
        case 'r':
            return 0
        case 'o':
            return 1
        case 'y':
            return 2
        case 'g':
            return 3
        case 'b':
            return 4
        case 'v':
            return 5
        case _:
            raise Exception(f"Unexpected input '{c}'")


def parse(input: str) -> list[int]:
    return [color_to_value(c) for c in input]


def next_distance(curr: int, next: int) -> int:
    if curr > next:
        return 6 - (curr - next)
    elif curr == next:
        return 6
    else:
        return next - curr


def distance(program: list[int]) -> int:
    distance_traveled = 0
    current_waypoint = color_to_value("r")

    for waypoint in program:
        distance_traveled += next_distance(current_waypoint, waypoint)
        current_waypoint = waypoint

    return distance_traveled


def optimize(program: list[int]) -> list[int]:
    output = []
    wp_group = color_to_value("r")
    counter = Counter(program)
    waypoints = dict(counter.most_common())

    # In each loop, find the waypoint group that is furthest away
    while waypoints:
        wp_by_distance = sorted(
            ((next_distance(wp_group, wp_possible), wp_possible) for wp_possible in waypoints.keys()),
            key=lambda t: t[0],
            reverse=True
        )

        wp_group = wp_by_distance[0][1]
        wp_count = waypoints.pop(wp_group)
        output.extend(wp_group for _ in range(wp_count))

    return output


if __name__ == "__main__":
    with open("input.txt", 'r') as f:
        program = parse(f.readline().strip())

    # Part 1
    solution_1 = distance(program)
    print(f"Day 2 Part 1: {solution_1}")

    # Part 2
    solution_2 = distance(optimize(program))
    print(f"Day 2 Part 2: {solution_2}")
