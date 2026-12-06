import sys
from pathlib import Path


def read_input(path):
    return [list(line) for line in Path(path).read_text().splitlines()]


def part1(lines):
    count = 0
    for row in range(len(lines)):
        for col in range(len(lines[row])):
            if lines[row][col] == "#":
                # walk down the same column, from the next row to the bottom
                for below in range(row + 1, len(lines)):
                    d = below - row  # side length of the square
                    right = col + d
                    if right >= len(lines[row]):
                        break  # square would go past the right edge
                    if (
                        lines[below][col] == "#"      # bottom-left
                        and lines[row][right] == "#"  # top-right
                        and lines[below][right] == "#"  # bottom-right
                    ):
                        count += 1
    return count


def is_tree(lines, row, col):
    """True if (row, col) is inside the map and holds a tree."""
    return 0 <= row < len(lines) and 0 <= col < len(lines[row]) and lines[row][col] == "#"


def part2(lines):
    count = 0
    for row in range(len(lines)):
        for col in range(len(lines[row])):
            if lines[row][col] == "#":
                # pick a second tree as the next corner: it defines one side (dr, dc)
                for row2 in range(row, len(lines)):
                    for col2 in range(col + 1, len(lines[row2])):
                        if lines[row2][col2] != "#":
                            continue
                        dr = row2 - row
                        dc = col2 - col
                        # rotate the side 90 degrees to get the other side: (-dc, dr)
                        if (
                            is_tree(lines, row2 - dc, col2 + dr)    # third corner
                            and is_tree(lines, row - dc, col + dr)  # fourth corner
                        ):
                            count += 1
    return count


if __name__ == "__main__":
    input = read_input("input.txt")
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
