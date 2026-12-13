def get_input():
    with open("day4.txt", "r") as file:
        data = file.read()

    return data.splitlines()


def can_work(barcode, l):
    inst = ["?"] * l

    for i, x in enumerate(barcode):
        if x == "?":
            continue
        if inst[i % l] == "?":
            inst[i % l] = x

        if inst[i % l] != x:
            return False

    return True


def min_length(barcode):
    for i in range(1, len(barcode) + 1):
        if can_work(barcode, i):
            return i


def part1():
    codes = get_input()

    print(sum(min_length(i) for i in codes))


part1()


#----------


def part2():
    code = ""
    for i in get_input():
        code += i

    print(min_length(code))


part2()