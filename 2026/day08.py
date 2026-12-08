def part1():
    lines = [line.strip() for line in open("day08.txt").readlines()]
    password = lines[0].split(":")[1].strip()
    start = int(lines[1].split(":")[1])
    length = int(lines[2].split(":")[1])

    step = 0
    while len(password) < start + length:
        part = password[step:(2 * step) + 1]
        password = password + part[::-1]

        step += 1

    print(password[start - 1:start + length - 1])


def part2():
    pass


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
