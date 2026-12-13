def get_input():
    with open("day3.txt", "r") as file:
        data = file.read()

    return data.splitlines()


def is_square(grid, x, y, step):
    if x + step >= len(grid) or y + step >= len(grid[0]):
        return False

    for i in range(2):
        for j in range(2):
            if grid[x + i * step][y + j * step] == ".":
                return False

    return True


def count_squares(grid, x, y):
    num = 0
    for step in range(1, len(grid[0]) - y):
        if is_square(grid, x, y, step):
            num += 1

    return num


def part1():
    grid = get_input()

    total = 0
    for x in range(len(grid)):
        for y in range(len(grid[0])):
            if grid[x][y] == "#":
                total += count_squares(grid, x, y)

    print(total)


part1()


#---------


def is_rot_square(grid, x, y, x_step, y_step):
    for _ in range(4):
        if x < 0 or x >= len(grid) or y < 0 or y >= len(grid[0]):
            return False
        if grid[x][y] == ".":
            return False

        x += x_step
        y += y_step

        x_step, y_step = y_step, -x_step

    return True


def count_rot_squares(grid, x, y):
    num = 0

    for x_step in range(1, len(grid) - x):
        for y_step in range(1, len(grid[0]) - y):
            if is_rot_square(grid, x, y, x_step, y_step):
                num += 1

    return num


def part2():
    grid = get_input()

    total = 0
    for x in range(len(grid)):
        for y in range(len(grid[0])):
            if grid[x][y] == "#":
                total += count_squares(grid, x, y) + count_rot_squares(grid, x, y)
    
    print(total)


part2()