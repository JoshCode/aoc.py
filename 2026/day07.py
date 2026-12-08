def part1(input: list[str]) -> str:
    # result: int = 0

    symbols = parse(input)

    def filter_literals(x: tuple[str, Symbol]):
        return type(x[1]) is Literal

    resolved_symbols = set(dict(filter(filter_literals, symbols.items())).keys())
    unresolved_symbols = set(symbols.keys()).difference(resolved_symbols)
    values: dict[str, Coord] = {}

    for id in resolved_symbols:
        s = symbols[id]
        assert type(s) is Literal
        values[id] = s.value

    while "SHOVEL" not in resolved_symbols:
        print(len(unresolved_symbols))
        for id in unresolved_symbols:
            s = symbols[id]
            match s:
                case Relative(_, offset, s1):
                    if s1 not in resolved_symbols:
                        continue
                    # Else: resolve it
                    s1_value = values[s1]
                    value = Coord(s1_value.x + offset.x, s1_value.y + offset.y)
                    values[id] = value
                    resolved_symbols.add(id)
                case Between(_, s1, s2):
                    if s1 not in resolved_symbols or s2 not in resolved_symbols:
                        continue
                    # Else: resolve it
                    s1_value = values[s1]
                    s2_value = values[s2]
                    x = (s1_value.x + s2_value.x) / 2
                    y = (s1_value.y + s2_value.y) / 2
                    assert x.is_integer()
                    assert y.is_integer()
                    x = int(x)
                    y = int(y)
                    value = Coord(x, y)
                    values[id] = value
                    resolved_symbols.add(id)
                case _:
                    raise ValueError
        unresolved_symbols = set(symbols.keys()).difference(resolved_symbols)

    print(symbols)
    print(resolved_symbols)

    shovel = values["SHOVEL"]
    return f"{shovel.x},{shovel.y}"


def part2(input: list[str]) -> str:
    # result: int = 0

    symbols = parse(input)

    def filter_literals(x: tuple[str, Symbol]):
        return type(x[1]) is Literal

    resolved_symbols = set(dict(filter(filter_literals, symbols.items())).keys())
    unresolved_symbols = set(symbols.keys()).difference(resolved_symbols)
    values: dict[str, Coord] = {}

    for id in resolved_symbols:
        s = symbols[id]
        assert type(s) is Literal
        values[id] = s.value

    while "SHOVEL" not in resolved_symbols or "X" not in resolved_symbols:
        print(len(unresolved_symbols))

        for id in unresolved_symbols:
            s = symbols[id]
            match s:
                case Relative(_, offset, s1):
                    if s1 not in resolved_symbols:
                        continue
                    # Else: resolve it
                    s1_value = values[s1]
                    value = Coord(s1_value.x + offset.x, s1_value.y + offset.y)
                    values[id] = value
                    resolved_symbols.add(id)
                case Between(_, s1, s2):
                    if s1 not in resolved_symbols or s2 not in resolved_symbols:
                        continue
                    # Else: resolve it
                    s1_value = values[s1]
                    s2_value = values[s2]
                    x = (s1_value.x + s2_value.x) / 2
                    y = (s1_value.y + s2_value.y) / 2
                    assert x.is_integer()
                    assert y.is_integer()
                    x = int(x)
                    y = int(y)
                    value = Coord(x, y)
                    values[id] = value
                    resolved_symbols.add(id)
                case _:
                    raise ValueError
        unresolved_symbols = set(symbols.keys()).difference(resolved_symbols)

    print(symbols)
    print(resolved_symbols)

    x = values["X"]
    return f"{x.x},{x.y}"


import re
from dataclasses import dataclass


@dataclass
class Coord:
    x: int
    y: int


@dataclass
class Symbol:
    id: str


@dataclass
class Literal(Symbol):
    value: Coord


@dataclass
class Relative(Symbol):
    offset: Coord
    s1: str


@dataclass
class Between(Symbol):
    s1: str
    s2: str


literal_pattern = re.compile(r"(?P<id>\w+) is at (?P<val>\d+,\d+)")
relative_pattern = re.compile(
    r"(?P<id>\w+) is (?P<val>[-+]\d+,[-+]\d+) from (?P<s1>\w+)"
)
between_pattern = re.compile(r"(?P<id>\w+) is between (?P<s1>\w+) and (?P<s2>\w+)")


def parse(input: list[str]) -> dict[str, Symbol]:
    result: dict[str, Symbol] = {}

    for line in input:
        if m := literal_pattern.fullmatch(line):
            gd = m.groupdict()
            id = str(gd["id"])
            val = str(gd["val"])

            c1 = int(val.split(",")[0])
            c2 = int(val.split(",")[1])

            symbol = Literal(id, Coord(c1, c2))
            result[id] = symbol
        elif m := relative_pattern.fullmatch(line):
            gd = m.groupdict()
            id = str(gd["id"])
            val = str(gd["val"])
            s1 = str(gd["s1"])

            c1 = int(val.split(",")[0])
            c2 = int(val.split(",")[1])

            symbol = Relative(id, Coord(c1, c2), s1)
            result[id] = symbol
        elif m := between_pattern.fullmatch(line):
            gd = m.groupdict()
            id = str(gd["id"])
            s1 = str(gd["s1"])
            s2 = str(gd["s2"])

            symbol = Between(id, s1, s2)
            result[id] = symbol
        else:
            raise ValueError

    return result


# region Input file handling
def main():
    import io
    from pathlib import Path

    # Define the following tuples to easily switch what runs
    # First argument: If this part runs
    # Second argument: Given True on first, if the puzzle input runs on this part
    run_part1 = (True, True)
    run_part2 = (True, True)
    input_path = Path(__file__).parent
    day_number = int(Path(__file__).name[3:5])
    year_number = int(Path(__file__).parent.name)
    print(f"--- Running AoC {year_number}: Day {day_number:02} ---")

    example_file_path = input_path / f"data/day{day_number:02}-example.txt"
    input_file_path = input_path / f"data/day{day_number:02}-input.txt"

    if not input_file_path.exists():
        print(f"Input file {input_file_path} does not exist.")
        return
    if not example_file_path.exists():
        print(f"Example file {example_file_path} does not exist.")
        return

    with (
        open(example_file_path, "r", encoding="utf-8") as example_file,
        open(input_file_path, "r", encoding="utf-8") as input_file,
    ):
        example_lines: list[str] = []
        for row in example_file:
            example_lines.append(row.replace("\n", ""))

        input_lines: list[str] = []
        for row in input_file:
            input_lines.append(row.replace("\n", ""))

        out1_e, out1_i, out2_e, out2_i = (None, None, None, None)

        if run_part1[0]:
            print("-> Running part 1")
            print("   > Example")
            out1_e = part1(example_lines)
            if run_part1[1] and out1_e != 0:
                print("   > Input")
                out1_i = part1(input_lines)

        if run_part2[0]:
            example_file.seek(0, io.SEEK_SET)
            input_file.seek(0, io.SEEK_SET)

            print("-> Running part 2")
            print("   > Example")
            out2_e = part2(example_lines)
            if run_part2[1] and out2_e != 0:
                print("   > Input")
                out2_i = part2(input_lines)

        print()
        if out1_e is not None:
            print(f"{out1_e=}")
        if out1_i is not None:
            print(f"{out1_i=}")
        if out2_e is not None:
            print(f"{out2_e=}")
        if out2_i is not None:
            print(f"{out2_i=}")

        # Ask to submit answer
        if out1_i:
            ask_submit_answer(year_number, day_number, Part.PART1, out1_i)
        if out2_i:
            ask_submit_answer(year_number, day_number, Part.PART2, out2_i)


from enum import Enum, auto  # noqa: E402


class Part(Enum):
    PART1 = auto()
    PART2 = auto()


def ask_submit_answer(year: int, day: int, part: Part, part_answer: int):
    # Check current stars.
    # Don't ask to submit part 1 if a star was earned.
    # Don't ask to submit part 2 of both stars are earned.
    import subprocess

    # Command to run is aoc read --year <year> --day <day>
    # Check for line: It provides one gold star: *
    # Or: They provide two gold stars: **
    result = subprocess.run(
        ["aoc", "read", "--year", str(year), "--day", str(day)],
        capture_output=True,
        text=True,
        check=False,
    )
    output = result.stdout
    has_star1 = (
        "It provides one gold star: *" in output
        or "They provide two gold stars: **" in output
    )
    has_star2 = "They provide two gold stars: **" in output

    part_number = "1" if part is Part.PART1 else "2"
    has_star = has_star1 if part is Part.PART1 else has_star2
    if has_star or not part_answer:
        return

    submit: str = input(f"Submit part {part_number} answer ({part_answer})? [y/N]: ")
    if submit.lower() == "y":
        subprocess.run(
            [
                "aoc",
                "submit",
                "--year",
                str(year),
                "--day",
                str(day),
                part_number,
                str(part_answer),
            ],
            check=False,
        )


if __name__ == "__main__":
    main()
# endregion
