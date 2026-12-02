def get_input():
    with open("day2.txt", "r") as file:
        data = file.read()

    return data.strip()


def get_step_size(current, next):
    l = "roygbv"

    i1 = l.index(current)
    i2 = l.index(next)

    if (i2 > i1):
        return i2 - i1
    else:
        return len(l) - (i1 - i2)


def part1():
    program = get_input()
    total = 0
    current = "r"

    for i in program:
        total += get_step_size(current, i)
        current = i

    print(total)


part1()


#---------


def get_count(program):
    count = {i : 0 for i in "roygbv"}

    for i in program:
        count[i] += 1

    return count


def get_best_colour(current, counts):
    l = "roygbv"
    step = 6

    while counts[l[(l.index(current) + step) % len(l)]] == 0:
        step -= 1

    return l[(l.index(current) + step) % len(l)], step


def part2():
    program = get_input()
    counts = get_count(program)

    total = 0
    current = "r"
    for _ in range(len(program)):
        new_colour, step = get_best_colour(current, counts)
        counts[new_colour] -= 1
        total += step
        current = new_colour

    print(total)


part2()