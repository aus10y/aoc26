import sys
from enum import Enum
from itertools import product
from typing import Iterable, Set, Tuple


class Button(Enum):
    Value = 0
    Multiply = 1
    Divide = 2
    Replace = 3
    Oct = 4
    Bksp = 5


def parse(line: str) -> list[Tuple[Button, int, int]]:
    line = line.rstrip()
    sections = (b.replace("[", "").replace("]", "") for b in line.split(" "))

    buttons = []
    for section in sections:
        if "oct" in section:
            buttons.append((Button.Oct, 0, 0))
        elif "->" in section:
            vals = section.split("->")
            v_0, v_1 = int(vals[0]), int(vals[1])
            buttons.append((Button.Replace, v_0, v_1))
        elif "*" in section:
            v_0 = int(section[1:])
            buttons.append((Button.Multiply, v_0, 0))
        elif "/" in section:
            v_0 = int(section[1:])
            buttons.append((Button.Divide, v_0, 0))
        elif "bksp" in section:
            buttons.append((Button.Bksp, 0, 0))
        else:
            v_0 = int(section)
            buttons.append((Button.Value, v_0, 0))
    return buttons


def _evaluate(initial_state: int, buttons: Iterable[Tuple[Button, int, int]]) -> int:
    state = initial_state
    for button, v0, v1 in buttons:
        match button:
            case Button.Value:
                state = int(f"{str(state)}{v0}")
            case Button.Bksp:
                if len(str(state)) == 1:
                    state = 0
                else:
                    state = int(f"{str(state)[:-1]}")
            case Button.Divide:
                state = state // v0
            case Button.Multiply:
                state = state * v0
            case Button.Replace:
                state = int(str(state).replace(str(v0), str(v1)))
            case Button.Oct:
                state = int(oct(state)[2:])

    return state


def reachable(buttons: Iterable[Tuple[Button, int, int]], presses=3) -> Set[int]:
    """
    For the given buttons:
    - Find every combination of buttons using 0 to `presses`
    - Evaluate the combination of buttons to find the value it generates
    """
    values = set()
    for i in range(1, presses + 1):
        combinations = product(buttons, repeat=i)
        for combination in combinations:
            value = _evaluate(0, combination)
            values.add(value)
    return values


if __name__ == "__main__":
    """
    # Run the given test case
    python solution.py "[9] [*9] [/2] [1->9] [oct] [bksp]"
    """

    if len(sys.argv) > 1:
        buttons = parse(sys.argv[1])
        values = reachable(buttons)
        print(f"Test: {sorted(values)}")
        sys.exit()

    with open('input.txt', 'r') as f:
        buttons = parse(f.readline())

    print(f"{buttons}")

    # Day 5 Part 1
    values = reachable(buttons)
    print(f"Day 5 Part 1: sum of reachable values = {sum(values)}")
