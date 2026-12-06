import sys
from pathlib import Path
from collections import Counter

INPUT = Path(__file__).parent / "input.txt"

def read_lines(path):
    return Path(path).read_text().splitlines()[0]

def part1(waypoints, program):
    total_distance = 0
    for code in program:
        for position, w in enumerate(waypoints[1:] + waypoints[:1],start =1):
            if code == w:
                waypoints = waypoints[position:] + waypoints[:position]
                total_distance += position
                break
    return total_distance

def part2(waypoints, program):
    remaining = Counter(program)
    total_distance = 0
    for _ in range(len(program)):
        options = waypoints[1:] + waypoints[:1]
        for position in range(6, 0, -1):
            w = options[position - 1]
            if remaining[w] > 0:
                remaining[w] -= 1
                waypoints = waypoints[position:] + waypoints[:position]
                total_distance += position
                break
    return total_distance


if __name__ == "__main__":
    program = read_lines(INPUT)
    print("Part 1:", part1(waypoints="roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv", program=program))
    print("Part 2:", part2(waypoints="roygbv", program=program))
