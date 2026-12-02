from collections import Counter


def part1():
    program = open("day02.txt").read().strip()
    waypoint_pattern = "roygbv"
    waypoints = waypoint_pattern
    position = 0

    for step in program:
        next_position = waypoints.find(step, position + 1)

        if next_position == -1:
            waypoints += waypoint_pattern

            next_position = waypoints.find(step, position + 1)

        position = next_position

    print(position)


def part2():
    program = Counter(open("day02.txt").read().strip())

    waypoint_pattern = "roygbv"
    waypoints = waypoint_pattern
    position = 0

    while len(program) > 0:
        max_next_position = -1
        max_step = None

        for step in program:
            next_position = waypoints.find(step, position + 1)

            if next_position == -1:
                waypoints += waypoint_pattern

                next_position = waypoints.find(step, position + 1)

            if next_position > max_next_position:
                max_next_position = next_position
                max_step = step

        position = max_next_position
        decrement_or_remove(program, max_step)

    print(position)


def decrement_or_remove(counter, color):
    if counter[color] == 1:
        del counter[color]
    else:
        counter[color] -= 1


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
