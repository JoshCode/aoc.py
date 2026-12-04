def part1(input: list[str]) -> int:
    result: int = 0

    parsed: list[int] = []
    for line in input:
        num = int(line)
        parsed.append(num)

    d: dict[int, int] = {}
    for num in parsed:
        if num in d:
            d[num] += 1
        else:
            d[num] = 1

    d_sort = sorted(d, key=lambda x: d[x], reverse=True)

    result = d_sort[0] * d_sort[1] * d_sort[2]

    return result


def part2(input: list[str]) -> int:
    result: int = 0

    parsed: list[int] = []
    for line in input:
        num = int(line)
        parsed.append(num)

    d: dict[int, int] = {}
    for num in parsed:
        if num in d:
            d[num] += 1
        else:
            d[num] = 1

    d_sort = sorted(d, key=lambda x: d[x], reverse=False)

    result = d_sort[0] * d_sort[1] * d_sort[2]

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
    print(f"--- Running AoC {year_number}: Day {day_number} ---")

    with (
        open(
            input_path / f"data/day{day_number}-example.txt", "r", encoding="utf-8"
        ) as example_file,
        open(
            input_path / f"data/day{day_number}-input.txt", "r", encoding="utf-8"
        ) as input_file,
    ):
        example_lines: list[str] = []
        for row in example_file:
            example_lines.append(row.replace("\n", ""))

        input_lines: list[str] = []
        for row in input_file:
            input_lines.append(row.replace("\n", ""))

        out1_e, out1_i, out2_e, out2_i = ("", "", "", "")

        if run_part1[0]:
            print("-> Running part 1")
            print("   > Example")
            out1_e = part1(example_lines)
            if run_part1[1]:
                print("   > Input")
                out1_i = part1(input_lines)

        if run_part2[0]:
            example_file.seek(0, io.SEEK_SET)
            input_file.seek(0, io.SEEK_SET)

            print("-> Running part 2")
            print("   > Example")
            out2_e = part2(example_lines)
            if run_part2[1]:
                print("   > Input")
                out2_i = part2(input_lines)

        print()
        if run_part1[0]:
            print(f"{out1_e=}")
            if run_part1[1]:
                print(f"{out1_i=}")
        if run_part2[0]:
            print(f"{out2_e=}")
            if run_part2[1]:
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
