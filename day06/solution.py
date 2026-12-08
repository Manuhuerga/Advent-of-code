import sys
from collections import defaultdict, deque
from pathlib import Path


def read_input(path):
    """Return the wiring as {light: set of connected lights}, in both directions."""
    graph = defaultdict(set)
    for line in Path(path).read_text().splitlines():
        if not line.strip():
            continue
        light, others = line.split("-")
        for other in others.split(","):
            graph[int(light)].add(int(other))
            graph[int(other)].add(int(light))  # connections go both ways
    return graph


def part1(graph):
    # Corners are the only lights with exactly 2 wires.
    corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]

    # Walk out from all corners at the same time (BFS) and record how far
    # each light is from its closest corner.
    distance = {corner: 0 for corner in corners}
    queue = deque(corners)
    while queue:
        light = queue.popleft()
        for neighbor in graph[light]:
            if neighbor not in distance:
                distance[neighbor] = distance[light] + 1
                queue.append(neighbor)

    # The middle light is the one farthest from every corner.
    return max(distance, key=distance.get)


def part2(graph):
    return 0


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "input.txt"
    graph = read_input(path)
    print("Part 1:", part1(graph))
    print("Part 2:", part2(graph))
