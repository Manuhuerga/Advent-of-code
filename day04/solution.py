import sys
from pathlib import Path


def read_input(path):
    return Path(path).read_text().splitlines()


def fits(barcode, size):
    # slot k of the instructions prints positions k, k + size, k + 2*size, ...
    for k in range(size):
        color = None
        for i in range(k, len(barcode), size):
            if barcode[i] == "?":
                continue  # illegible: any color works
            if color is None:
                color = barcode[i]
            elif barcode[i] != color:
                return False  # two different colors need the same slot
    return True


def fewest_instructions(barcode):
    for size in range(1, len(barcode) + 1):
        if fits(barcode, size):
            return size
    return 1  # empty barcode


def part1(lines):
    total = 0
    for barcode in lines:
        total += fewest_instructions(barcode)
    return total


def part2(lines):
    # the whole document is one barcode
    barcode = "".join(lines)
    return fewest_instructions(barcode)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "input.txt"
    lines = read_input(path)
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
