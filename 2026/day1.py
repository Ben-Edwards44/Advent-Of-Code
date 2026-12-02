def get_input():
    with open("day1.txt", "r") as file:
        data = file.read()

    return [int(i) for i in data.splitlines()]


def get_occurences(ids):
    count = {}

    for i in ids:
        if i in count:
            count[i] += 1
        else:
            count[i] = 1

    return count


def get_max(count):
    max_id = 0
    max_count = 0
    for k, v in count.items():
        if v > max_count:
            max_id = k
            max_count = v

    return max_id


def part1():
    ids = get_input()
    counts = get_occurences(ids)

    total = 1
    for _ in range(3):
        max_id = get_max(counts)
        counts[max_id] = 0

        total *= max_id

    print(total)


part1()


#--------------


def get_min(count):
    min_id = 0
    min_count = 1 << 32 - 1
    for k, v in count.items():
        if v < min_count:
            min_id = k
            min_count = v

    return min_id


def part2():
    ids = get_input()
    counts = get_occurences(ids)

    total = 1
    for _ in range(3):
        min_id = get_min(counts)
        counts[min_id] = 1 << 32 - 1

        total *= min_id

    print(total)


part2()


#<935441352