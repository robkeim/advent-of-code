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
    pass


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
