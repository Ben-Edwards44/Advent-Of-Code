class Matrix:
    def __init__(self, items):
        self.items = items

    def row_mult(self, scalar, row_inx):
        self.items[row_inx] = [i * scalar for i in self.items[row_inx]]

    def row_add(self, scalar, of, to):
        self.items[to] = [x + scalar * self.items[of][i] for i, x in enumerate(self.items[to])]

    def row_swap(self, inx1, inx2):
        self.items[inx1], self.items[inx2] = self.items[inx2], self.items[inx1]

    def row_reduce(self):
        pivot_row = 0
        for pivot_col in range(len(self.items[0])):
            if pivot_row >= len(self.items):
                break

            for x in range(pivot_row, len(self.items)):
                if self.items[x][pivot_col] != 0:
                    self.row_swap(pivot_row, x)
                    break

            if self.items[pivot_row][pivot_col] == 0:
                continue

            self.row_mult(1 / self.items[pivot_row][pivot_col], pivot_row)  #make sure leading 1

            #set others to 0
            for x in range(len(self.items)):
                if x == pivot_row:
                    continue

                self.row_add(-self.items[x][pivot_col], pivot_row, x)

            pivot_row += 1


def get_input():
    with open("day7.txt", "r") as file:
        data = file.read()

    return data.splitlines()


def extract_vars(insts):
    vars = set()
    for i in insts:
        l = i.split(" ")
        vars.add(l[0])

        if l[3] == "from":
            vars.add(l[4])
        if l[2] == "between":
            vars.add(l[3])
            vars.add(l[5])

    return list(vars)


def parse_inst(inst, vars, x_system, y_system):
    inst = inst.split(" ")

    if inst[2] == "at":
        x, y = map(int, inst[3].split(","))

        var_inx = vars.index(inst[0])

        x_row = [1 if i == var_inx else 0 for i in range(len(vars))] + [x]
        y_row = [1 if i == var_inx else 0 for i in range(len(vars))] + [y]
    elif inst[3] == "from":
        dx, dy = map(int, inst[2].split(","))

        v1 = vars.index(inst[0])
        v2 = vars.index(inst[4])

        x_row = [1 if i == v1 else (-1 if i == v2 else 0) for i in range(len(vars))] + [dx]
        y_row = [1 if i == v1 else (-1 if i == v2 else 0) for i in range(len(vars))] + [dy]
    else:
        v1 = vars.index(inst[0])
        v2 = vars.index(inst[3])
        v3 = vars.index(inst[5])

        x_row = [2 if i == v1 else (-1 if i == v2 or i == v3 else 0) for i in range(len(vars))] + [0]
        y_row = [i for i in x_row]

    x_system.append(x_row)
    y_system.append(y_row)


def build_matrix(insts, vars):
    x_system = []
    y_system = []
    for i in insts:
        parse_inst(i, vars, x_system, y_system)

    mx = Matrix(x_system)
    my = Matrix(y_system)

    mx.row_reduce()
    my.row_reduce()

    return mx.items, my.items


def get_coord(items, var_inx):
    for i in items:
        good = True
        for j, k in enumerate(i[:-1]):
            if j == var_inx and k != 1:
                good = False
            elif j != var_inx and k != 0:
                good = False

        if good:
            return int(i[-1])


def part1and2():
    insts = get_input()
    vars = extract_vars(insts)
    x_system, y_system = build_matrix(insts, vars)

    shovel = vars.index("SHOVEL")
    x = vars.index("X")

    print(f"{get_coord(x_system, shovel)},{get_coord(y_system, shovel)}")
    print(f"{get_coord(x_system, x)},{get_coord(y_system, x)}")


part1and2()