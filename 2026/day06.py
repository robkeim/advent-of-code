import math
from collections import defaultdict, deque


def part1():
    lines = [line.strip() for line in open("day06.txt").readlines()]

    connections = defaultdict(set)

    for line in lines:
        left, rest = line.split("-")

        for right in rest.split(","):
            connections[left].add(right)
            connections[right].add(left)

    grid_size = math.isqrt(len(connections))

    for node in connections:
        if max_distance(node, grid_size, connections) == grid_size - 1:
            print(node)
            break


def max_distance(start, grid_size, connections):
    result = 0

    to_process = deque([(start, 0)])
    seen = set()

    while len(to_process) > 0:
        node, steps = to_process.popleft()

        if node in seen:
            continue

        seen.add(node)
        result = max(result, steps)

        for edge in connections[node]:
            to_process.append((edge, steps + 1))

    return result


def part2():
    pass


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
