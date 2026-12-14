from sys import setrecursionlimit
setrecursionlimit(10000)


class Light:
    def __init__(self, id):
        self.id = id
        self.connected_to = set()


def get_input():
    with open("day6.txt", "r") as file:
        data = file.read()

    lights = {}

    for i in data.splitlines():
        a, bs = i.split("-")

        if a not in lights:
            lights[a] = Light(a)

        for b in bs.split(","):
            if b not in lights:
                lights[b] = Light(b)

            lights[a].connected_to.add(lights[b])
            lights[b].connected_to.add(lights[a])

    corners = [i for i in lights.values() if len(i.connected_to) == 2]
    edges = [i for i in lights.values() if len(i.connected_to) == 3]
    middles = [i for i in lights.values() if len(i.connected_to) == 4]

    return corners, edges, middles


def can_place(grid, x, y, light):
    above = x == 0 or light in grid[x - 1][y].connected_to
    left = y == 0 or light in grid[x][y - 1].connected_to

    return above and left


def place_light(grid, x, y, corners, edges, middles):    
    if x == len(grid):
        completeds.append([[i for i in x] for x in grid])

        return

    if x == 0 or x == len(grid) - 1:
        if y == 0 or y == len(grid[0]) - 1:
            lights = corners
        else:
            lights = edges
    else:
        if y == 0 or y == len(grid[0]) - 1:
            lights = edges
        else:
            lights = middles

    for i in [l for l in lights]:
        if can_place(grid, x, y, i):
            grid[x][y] = i

            lights.remove(i)

            if y < len(grid[x]) - 1:
                place_light(grid, x, y + 1, corners, edges, middles)
            else:
                place_light(grid, x + 1, 0, corners, edges, middles)

            lights.append(i)

            grid[x][y] = None


def pr(grid):
    for i in grid:
        print(",".join(x.id if x is not None else "x" for x in i))

    print()


def part1():
    global completeds
    completeds = []

    corners, edges, middles = get_input()

    grid_size = int((len(corners) + len(edges) + len(middles)) ** 0.5)
    mid = grid_size // 2

    grid = [[None for _ in range(grid_size)] for _ in range(grid_size)]

    place_light(grid, 0, 0, corners, edges, middles)

    print(completeds[0][mid][mid].id)


part1()


#-----------


def get_coords(grid, id):
    for i, x in enumerate(grid):
            for j, k in enumerate(x):
                if k.id == id:
                    return (i, j)


def correct_orientation(grid):
    one = get_coords(grid, "1")
    two = get_coords(grid, "2")
    three = get_coords(grid, "3")

    xs = two[0] < one[0] and one[0] < three[0]
    ys = one[1] < three[1] and three[1] < two[1]

    return xs and ys


def part2():
    #part 1 already run and filled completeds
    grid = list(filter(correct_orientation, completeds))[0]

    one = get_coords(grid, "1")
    two = get_coords(grid, "2")
    target = get_coords(grid, "2026")

    step_x = (one[0] - two[0]) // (47 - 29)
    step_y = (two[1] - one[1]) // (59 - 30)

    translate_x = 47 - one[0]
    translate_y = 30 - one[1]

    target_x = target[0] * step_x + translate_x
    target_y = target[1] * step_y + translate_y

    print(f"{target_x},{target_y}")


part2()