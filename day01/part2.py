from pathlib import Path


def read_data() -> list[int]:
    path = Path(__file__).parent / "real.txt"
    file = path.open(encoding="utf-8")
    content = file.read()
    lines = content.splitlines()

    return [int(line) for line in lines]


def day01():
    data = read_data()
    count_map: dict[int, int] = {}

    for e in data:
        if not count_map.get(e):
            count_map[e] = 1
        else:
            count_map[e] += 1

    e_occ = [(e, occurrence) for e, occurrence in count_map.items()]
    e_occ.sort(reverse=False, key=lambda tuple: tuple[1])

    max0 = e_occ[0][0]
    max1 = e_occ[1][0]
    max2 = e_occ[2][0]

    return max0 * max1 * max2


result = day01()
print(result)
