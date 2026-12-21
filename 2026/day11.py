def get_input():
    with open("day11.txt",  "r") as file:
        data = file.read()

    return [i.split(" ") for i in data.splitlines()]


def run_inst(acc, inst):
    if "if" in inst:
        cond = inst[-2]
        n = int(inst[-1])

        if cond == "<" and not acc < n:
            return acc
        elif cond == ">" and not acc > n:
            return acc

    if inst[3] == "+":
        return acc + int(inst[4])
    else:
        return int(inst[2]) - acc


def part1():
    insts = get_input()

    acc = 2026
    for i in insts:
        acc = run_inst(acc, i)

    print(acc)


part1()


#------


INF = 1 << 63


class Range:
    def __init__(self, a, b):
        self.a = a
        self.b = b
        self.length = self.b - self.a + 1

    def is_empty(self):
        return self.a > self.b

    def intersect(self, other):
        new_a = max(self.a, other.a)
        new_b = min(self.b, other.b)

        return Range(new_a, new_b)

    def try_union(self, other):
        if self.b < other.a - 1 or other.b < self.a - 1:
            return  #disjoint

        new_a = min(self.a, other.a)
        new_b = max(self.b, other.b)

        return Range(new_a, new_b)

    def __repr__(self):
        return f"r[{self.a}, {self.b}]"


def union_ranges(ranges):
    if len(ranges) == 0:
        return []

    result = None
    for i in range(len(ranges)):
        for j in range(i + 1, len(ranges)):
            result = ranges[i].try_union(ranges[j])

            if result is not None:
                break

        if result is not None:
            break

    if result is None:
        return ranges
    else:
        unmerged = [q for p, q in enumerate(ranges) if p != i and p != j]
        return [result] + union_ranges(unmerged)


def invert_non_conditional(inst, want_out_range):
    if inst[3] == "+":
        if want_out_range.a is None:
            new_a = None
        else:
            new_a = want_out_range.a - int(inst[4])

        if want_out_range.b is None:
            new_b = None
        else:
            new_b = want_out_range.b - int(inst[4])
    else:
        if want_out_range.a is None:
            new_b = None
        else:
            new_b = int(inst[2]) - want_out_range.a

        if want_out_range.b is None:
            new_a = None
        else:
            new_a = int(inst[2]) - want_out_range.b

    return Range(new_a, new_b)


def get_possible_inputs(inst, want_out):
    if want_out.is_empty():
        return []

    normal = invert_non_conditional(inst, want_out)

    if "if" not in inst:
        if normal.is_empty():
            return []
        else:
            return [normal]

    cond = inst[-2]
    n = int(inst[-1])

    possible = []
    if cond == "<":
        possible.append(want_out.intersect(Range(n, INF)))
        possible.append(normal.intersect(Range(-INF, n - 1)))
    else:
        possible.append(want_out.intersect(Range(-INF, n)))
        possible.append(normal.intersect(Range(n + 1, INF)))

    return [i for i in possible if not i.is_empty()]


def invert_inst(inst, all_want_out_ranges):
    possible = []
    for i in all_want_out_ranges:
        possible += get_possible_inputs(inst, i)

    return union_ranges(possible)


def invert_all(insts):
    all_want_out_ranges = [Range(2026, 2026)]
    done = 0
    for i in insts[::-1]:
        all_want_out_ranges = invert_inst(i, all_want_out_ranges)
        done += 1

    return all_want_out_ranges


def part2():
    insts = get_input()
    final_ranges = invert_all(insts)
    total = sum(i.length for i in final_ranges)

    print(total)


part2()