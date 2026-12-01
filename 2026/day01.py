from collections import Counter


def part1():
    counts = Counter([int(number.strip()) for number in open("day01.txt").readlines()])
    counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    print(counts[0][0] * counts[1][0] * counts[2][0])


def part2():
    counts = Counter([int(number.strip()) for number in open("day01.txt").readlines()])
    counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    print(counts[-1][0] * counts[-2][0] * counts[-3][0])


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
