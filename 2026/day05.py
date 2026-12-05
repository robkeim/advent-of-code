import math
from collections import deque
from itertools import product


def part1():
    instructions = [line.strip()[1:-1] for line in open("day05.txt").read().split()]
    unique_values = set()

    for instruction in instructions:
        unique_values.add(apply_instruction(instruction, 0))

    for instruction1, instruction2 in product(instructions, repeat=2):
        value = apply_instruction(instruction1, 0)
        value = apply_instruction(instruction2, value)

        unique_values.add(value)

    for instruction1, instruction2, instruction3 in product(instructions, repeat=3):
        value = apply_instruction(instruction1, 0)
        value = apply_instruction(instruction2, value)
        value = apply_instruction(instruction3, value)

        unique_values.add(value)

    print(sum(unique_values))


def apply_instruction(instruction, value):
    if instruction[0] == "*":
        return value * int(instruction[1:])
    elif instruction[0] == "/":
        return math.floor(value / int(instruction[1:]))
    elif "->" in instruction:
        old, new = instruction.split("->")
        return int(str(value).replace(old, new))
    elif instruction == "oct":
        return int(oct(value)[2:])
    elif instruction == "bksp":
        value = str(value)

        if len(value) == 1:
            return 0

        return int(value[:-1])
    else:
        if value == 0:
            return int(instruction)

        return int(str(value) + instruction)


def test_apply_instruction():
    # Test [A]
    assert apply_instruction("3", 0) == 3
    assert apply_instruction("3", 3) == 33

    # Test [*A]
    assert apply_instruction("*11", 0) == 0
    assert apply_instruction("*11", 123) == 1353

    # Test [/A]
    assert apply_instruction("/7", 118) == 16
    assert apply_instruction("/7", 16) == 2

    # Test [A->B]
    assert apply_instruction("1->8", 101) == 808
    assert apply_instruction("0->8", 0) == 8

    # Test [oct]
    assert apply_instruction("oct", 123) == 173
    assert apply_instruction("oct", 173) == 255

    # Test [bksp]
    assert apply_instruction("bksp", 26) == 2
    assert apply_instruction("bksp", 2) == 0
    assert apply_instruction("bksp", 0) == 0


def part2():
    instructions = [line.strip()[1:-1] for line in open("day05.txt").read().split()]
    unique_values = {0}
    to_process = deque([0])

    while len(to_process) > 0:
        value = to_process.popleft()

        for instruction in instructions:
            next_value = apply_instruction(instruction, value)

            if next_value < 10_000 and next_value not in unique_values:
                unique_values.add(next_value)
                to_process.append(next_value)

    print(sum(unique_values))


def main():
    test_apply_instruction()
    part1()
    part2()


if __name__ == "__main__":
    main()
