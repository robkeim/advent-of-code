from collections import defaultdict


def part1():
    grid = [line.strip() for line in open("day03.txt").readlines()]
    num_r = len(grid)
    num_c = len(grid[0])

    trees = set()
    trees_row_to_col = defaultdict(set)

    for r in range(num_r):
        for c in range(num_c):
            if grid[r][c] == "#":
                trees.add((r,c))
                trees_row_to_col[r].add(c)

    num_squares = 0

    for r1 in trees_row_to_col:
        row = sorted(list(trees_row_to_col[r1]))

        for i in range(len(row)):
            for j in range(i + 1, len(row)):
                c1 = row[i]
                c2 = row[j]
                delta = c2 - c1

                if delta <= 0 or (r1 + delta, c1) not in trees or (r1 + delta, c2) not in trees:
                    continue

                num_squares += 1

    print(num_squares)


def part2():
    grid = [line.strip() for line in open("day03.txt").readlines()]
    num_r = len(grid)
    num_c = len(grid[0])

    trees = set()

    for r in range(num_r):
        for c in range(num_c):
            if grid[r][c] == "#":
                trees.add((r, c))

    tree_list = sorted(list(trees))
    num_squares = 0

    for i in range(len(tree_list)):
        for j in range(i + 1, len(tree_list)):
            r1, c1 = tree_list[i]
            r2, c2 = tree_list[j]

            dr = r2 - r1
            dc = c2 - c1

            r3 = r2 + dc
            c3 = c2 - dr

            r4 = r3 - dr
            c4 = c3 - dc

            if (r3, c3) in trees and (r4, c4) in trees:
                num_squares += 1

    print(num_squares // 2)


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
