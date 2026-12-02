from collections import Counter
from pathlib import Path

POS_BY_CHAR = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
ORDER = ("r", "v", "b", "g", "y", "o")


def read_data(filename: str) -> str:
    path = Path(__file__).with_name(filename)
    return path.read_text(encoding="utf-8").strip()


def part1(program: str) -> int:
    ring_size = len(POS_BY_CHAR)
    distance = 0
    current_pos = 0

    for char in program:
        dest_pos = POS_BY_CHAR[char]
        distance += ((dest_pos - current_pos - 1) % ring_size) + 1
        current_pos = dest_pos

    return distance


def part2(program: str) -> int:
    counts = Counter(program)
    reordered = "".join(char * counts[char] for char in ORDER)
    return part1(reordered)


if __name__ == "__main__":
    program = read_data("real.txt")
    print(part2(program))
