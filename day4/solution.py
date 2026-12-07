import sys


def parse(file) -> list[str]:
    barcodes = []
    for line in file:
        barcodes.append(line.rstrip())
    return barcodes


def minimize(barcode: str) -> str:
    unique_symbols = set(barcode.replace("?", ""))
    min_len = max(1, len(unique_symbols))
    max_len = len(barcode)

    solution: list[None | str] = []

    # Iterate over the possible solution sizes.
    for length in range(min_len, max_len + 1):

        # Use `slots` to check for aliases
        slots: list[None | str] = [None for _ in range(length)]

        alias_break = False
        for i, symbol in enumerate(barcode):
            if symbol == "?":
                continue

            # Does the symbol alias to unique slots modulo the 'length'?
            i_check = i % length
            if slots[i_check] is None:
                slots[i_check] = symbol
            elif slots[i_check] == symbol:
                pass
            else:
                # We've found a collisiona
                alias_break = True
                break

        if alias_break:
            continue
        else:
            solution = slots
            break

    return ''.join(c if c is not None else 'r' for c in solution)


if __name__ == "__main__":
    """
    # Run all the given test cases
    python solution.py rgbrgbrgbr ?rv o??v???y ??bg?v?? ??b????? ???
    """

    if len(sys.argv) > 1:
        total_instructions = 0
        for barcode in sys.argv[1:]:
            min_barcode = minimize(barcode)
            total_instructions += len(min_barcode)
            print(f"{barcode} -> {min_barcode} ({len(min_barcode)})")
        print(f"Total Instructions: {total_instructions}")
        sys.exit()

    with open('input.txt', 'r') as f:
        barcodes = parse(f)

    # Part 1
    total_instructions = sum(len(minimize(barcode)) for barcode in barcodes)
    print(f"Day 4 Part 1 - Total Instructions: {total_instructions}")

    # Part 2
    full_barcode = "".join(barcodes)
    total_instructions = len(minimize(full_barcode))
    print(f"Day 4 Part 2 - Total Instructions: {total_instructions}")
