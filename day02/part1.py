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


program = read_data()
result = part1(program)
print(result)
