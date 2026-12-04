from collections import defaultdict


def part1():
    barcodes = [line.strip() for line in open("day04.txt").readlines()]

    total_instructions = 0

    for barcode in barcodes:
        total_instructions += min_instructions(barcode)

    print(total_instructions)


def min_instructions(barcode):
    length = len(barcode)

    for size in range(1, length + 1):
        groups = defaultdict(set)

        for offset in range(length // size + 1):
            for i in range(size):
                index = offset * size + i

                if index < length:
                    groups[i].add(barcode[offset * size + i])

        has_match = True

        for group in groups.values():
            if len(group) > 2 or (len(group) == 2 and "?" not in group):
                has_match = False

        if has_match:
            return size


    raise Exception("No match found")


def part2():
    barcode = "".join([line.strip() for line in open("day04.txt").readlines()])
    print(min_instructions(barcode))


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
