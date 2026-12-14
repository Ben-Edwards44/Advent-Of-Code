class Button:
    def __init__(self, text):
        text = text[1:-1]

        if text == "oct":
            self.type = 4
        elif text == "bksp":
            self.type = 5
        elif text[0] == "*":
            self.type = 1
            self.num = int(text[1:])
        elif text[0] == "/":
            self.type = 2
            self.num = int(text[1:])
        elif ">" in text:
            self.type = 3

            a, b = text.split("->")
            self.a = a
            self.b = b
        else:
            self.type = 0
            self.num = text

    def apply(self, screen):
        if self.type == 0:
            if screen == "0":
                return self.num
            else:
                return screen + self.num
        elif self.type == 1:
            return str(int(screen) * self.num)
        elif self.type == 2:
            return str(int(screen) // self.num)
        elif self.type == 3:
            return screen.replace(self.a, self.b)
        elif self.type == 4:
            return oct(int(screen))[2:]
        elif self.type == 5:
            if len(screen) == 1:
                return "0"
            else:
                return screen[:-1]


def get_input():
    with open("day5.txt", "r") as file:
        data = file.read()

    return [Button(i) for i in data.strip().split(" ")]


def apply_buttons(buttons, screen, depth, reachable):
    if depth == 3:
        reachable.add(int(screen))
        return

    for i in buttons:
        apply_buttons(buttons, i.apply(screen), depth + 1, reachable)


def part1():
    buttons = get_input()
    reachable = set()
    apply_buttons(buttons, "0", 0, reachable)

    print(sum(reachable))


part1()


#-------


def new_apply(screen, button):
    new_screen = button.apply(screen)

    if len(new_screen) > 4:
        new_screen = screen

    return new_screen


def bfs(buttons):
    unvisited = ["0"]
    visited = set()

    while len(unvisited) > 0:
        screen = unvisited.pop()
        visited.add(screen)

        for i in buttons:
            new_screen = new_apply(screen, i)

            if new_screen not in visited and new_screen not in unvisited:
                unvisited.append(new_screen)

    return sum(int(i) for i in visited)


def part2():
    buttons = get_input()

    print(bfs(buttons))


part2()