import sys
from pathlib import Path
from collections import Counter
from math import prod

INPUT = Path(__file__).parent / "input.txt"

def read_input():
    return INPUT.read_text().splitlines()

def part1(lines):
    counts = Counter(lines)
    sorted_counts = sorted(counts, key=lambda x: counts[x], reverse=True)
    return prod(int(sorted_counts[i]) for i in range(3))


def part2(lines):
    counts = Counter(lines)
    sorted_counts = sorted(counts, key=lambda x: counts[x], reverse=False)
    return prod(int(sorted_counts[i]) for i in range(3))


if __name__ == "__main__":
    lines = read_input()
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
