from collections import deque


def part1():
    grids = [line.split() for line in open("day10.txt").read().split("\n\n")]

    total_cost = 1

    for grid in grids:
        num_r = len(grid)
        num_c = len(grid[0])

        path_tiles = set()
        shelters = set()
        robots = []

        for r in range(num_r):
            for c in range(num_c):
                if grid[r][c] == "@":
                    robots.append((r, c))
                elif grid[r][c] == ".":
                    path_tiles.add((r, c))
                elif grid[r][c] == "S":
                    path_tiles.add((r, c))
                    shelters.add((r, c))

        grid_cost = 0

        for r, c in robots:
            grid_cost += bfs(r, c, path_tiles, shelters)

        total_cost *= grid_cost

    print(total_cost)


dr_dc = [(0, -1), (0, 1), (-1, 0), (1, 0)]


def bfs(start_r, start_c, path_tiles, shelters):
    seen = set()
    to_process = deque([(start_r, start_c, 0)])

    while len(to_process) > 0:
        r, c, num_steps = to_process.popleft()

        if (r, c) in seen:
            continue

        seen.add((r, c))

        if (r, c) in shelters:
            return num_steps

        for dr, dc in dr_dc:
            next_r = r + dr
            next_c = c + dc

            if (next_r, next_c) not in seen and (next_r, next_c) in path_tiles:
                to_process.append((next_r, next_c, num_steps + 1))

    raise "No shelter found"


def part2():
    pass


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
