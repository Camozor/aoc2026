from pathlib import Path


def read_data() -> str:
    path = Path(__file__).parent / "real.txt"
    file = path.open(encoding="utf-8")
    return file.read()


def day02():
    program = read_data()
    distance = 0
    pass


result = day02()
print(result)
