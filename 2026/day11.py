def part1():
    instructions = [line.strip().split()[2:] for line in open("day11.txt").readlines()]

    acc = 2026

    for instruction in instructions:
        if len(instruction) < 5 or should_apply(acc, instruction[5], extract_value(instruction[6], acc)):
            acc = combine(extract_value(instruction[0], acc), extract_value(instruction[2], acc), instruction[1])

    print(acc)


def extract_value(raw_value, acc):
    if raw_value == "acc":
        return acc
    else:
        return int(raw_value)


def combine(left_value, right_value, operator):
    if operator == "+":
        return left_value + right_value
    elif operator == "-":
        return left_value - right_value
    else:
        raise f"Invalid operator {operator}"


def should_apply(acc, operator, value):
    return (operator == "<" and acc < value) or (operator == ">" and acc > value)


def part2():
    pass


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
