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
    lines = [line.strip() for line in open("day08.txt").readlines()]
    seed = lines[0].split(":")[1].strip()
    start = int(lines[1].split(":")[1]) + 100_000_000_000_000
    length = int(lines[2].split(":")[1])

    print("".join([find_letter(seed, start + offset) for offset in range(0, length)]))


def find_letter(seed, position):
    if position <= len(seed):
        return seed[position - 1]

    cur_length = len(seed)
    step = 1

    while True:
        next_length = cur_length + step

        if position <= next_length:
            return find_letter(seed, step + (next_length - position))

        cur_length = next_length
        step += 1


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
