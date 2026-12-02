from pathlib import Path


def read_data() -> str:
    path = Path(__file__).parent / "real.txt"
    file = path.open(encoding="utf-8")
    return file.read().strip()


pos_by_char = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def from_char(c: str) -> int:
    return pos_by_char[c]


def part1(program):
    distance = 0
    current_pos = 0

    for c in program:
        destination_pos = from_char(c)
        increment_distance = (destination_pos - current_pos) % 6
        if increment_distance == 0:
            increment_distance = 6
        distance += increment_distance
        current_pos = destination_pos

    return distance


def part2():
    program = read_data()

    r_count = 0
    o_count = 0
    y_count = 0
    g_count = 0
    b_count = 0
    v_count = 0

    for c in program:
        if c == "r":
            r_count += 1
        if c == "o":
            o_count += 1
        if c == "y":
            y_count += 1
        if c == "g":
            g_count += 1
        if c == "b":
            b_count += 1
        if c == "v":
            v_count += 1

    new_program = (
        "r" * r_count
        + "v" * v_count
        + "b" * b_count
        + "g" * g_count
        + "y" * y_count
        + "o" * o_count
    )

    return part1(new_program)


result = part2()
print(result)
