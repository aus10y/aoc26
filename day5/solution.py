import sys
import time
from collections import deque
from enum import Enum
from functools import cache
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


def _evaluate(initial_state: int, button: Tuple[Button, int, int], max_val=9999) -> int:
    instruction, v0, v1 = button[0], button[1], button[2]
    match instruction:
        case Button.Value:
            state = int(f"{str(initial_state)}{v0}")
        case Button.Bksp:
            if len(str(initial_state)) == 1:
                state = 0
            else:
                state = int(f"{str(initial_state)[:-1]}")
        case Button.Divide:
            state = initial_state // v0
        case Button.Multiply:
            state = initial_state * v0
        case Button.Replace:
            state = int(str(initial_state).replace(str(v0), str(v1)))
        case Button.Oct:
            state = int(oct(initial_state)[2:])
        case _:
            state = initial_state
    if state > max_val:
        state = initial_state
    return state


@cache
def evaluate(
        initial_state: int,
        buttons: list[Tuple[Button, int, int]],
        max_val=9999) -> int:

    if len(buttons) == 0:
        return initial_state
    elif len(buttons) == 1:
        return _evaluate(initial_state, buttons[0], max_val=max_val)
    else:
        return evaluate(
            evaluate(initial_state, buttons[:1], max_val=max_val),
            buttons[1:],
            max_val=max_val
        )


def reachable(buttons: Iterable[Tuple[Button, int, int]], presses=None) -> Set[int]:
    """
    For the given buttons:
    - Find every combination of buttons using 0 to `presses`
    - Evaluate the combination of buttons to find the value it generates
    """
    presses = 3 if presses is None else presses

    values = set()
    for i in range(1, presses + 1):
        combinations = product(buttons, repeat=i)
        for combination in combinations:
            value = evaluate(0, combination)
            values.add(value)
    return values


def search(buttons: list[Tuple[Button, int, int]], n=100_000) -> set[int]:
    """
    Explore the reachable values from a starting value of 0, for each possible
    button press. Return the set of reachable values.

    Keep track of visited (state, button) pairs. Don't explore button presses
    that would bring the state over 9999.
    """
    visited: set[Tuple[int, Button]] = set()
    values: set[int] = set()

    queue: deque[Tuple[int, Tuple[Button, int, int]]] = deque()
    queue.extend((0, b) for b in buttons)

    i = 0
    while queue and (i < n if n is not None else True):
        i += 1

        state, press = queue.popleft()
        visited.add((state, press[0]))
        new_state = _evaluate(state, press)

        if new_state < 10_000:
            values.add(new_state)
            queue.extend(
                (new_state, b) for b in buttons
                if (new_state, b[0]) not in visited
            )

    print(f"i={i}, queue len: {len(queue)}")

    return values


if __name__ == "__main__":
    """
    # Run the given test case
    python solution.py "[9] [*9] [/2] [1->9] [oct] [bksp]"
    """

    if len(sys.argv) > 1:
        buttons = parse(sys.argv[1])
    else:
        with open('input.txt', 'r') as f:
            buttons = parse(f.readline())

    print(f"{buttons}")

    # Part 1
    values = reachable(buttons)
    print(f"Day 5 Part 1: sum of reachable values = {sum(values)}")

    # Part 2
    start = time.time()
    values = search(buttons, n=3_000_000)
    finish = time.time()
    print(f"Day 5 Part 2: sum of reachable values = {sum(values)} ({finish - start})")
