from math import ceil


def get_input():
    with open("day8.txt", "r") as file:
        data = file.read().splitlines()

    _, seed = data[0].split(": ")
    _, start = data[1].split(": ")
    _, length = data[2].split(": ")

    return seed, int(start), int(length)


def perform_step(n, prev):
    read = prev[n - 1 : 2 * n - 1]

    return prev + read[::-1]


def part1():
    seed, start, length = get_input()

    n = 1
    while len(seed) < start + length - 1:
        seed = perform_step(n, seed)
        n += 1

    print(seed[start - 1: start + length - 1])


part1()


#--------


def get_step_num(seed, pos):
    a = -1
    b = -1
    c = 2 * pos - 2 * len(seed)

    return ceil((-b - (b * b - 4 * a * c)**0.5) / (2 * a))


def get_read_pos(seed, pos):
    n = get_step_num(seed, pos)

    from_end_copy_block = len(seed) + n * (n + 1) // 2 - pos
    start_read_block = n

    read_pos = start_read_block + from_end_copy_block

    return read_pos


def get_char_pos(seed, pos):
    while pos > len(seed):
        pos = get_read_pos(seed, pos)

    return seed[pos - 1]


def part2():
    seed, start, length = get_input()

    start += 100000000000000

    password = ""
    for pos in range(start, start + length):
        password += get_char_pos(seed, pos)

    print(password)


part2()