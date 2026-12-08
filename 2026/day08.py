def part1(input: list[str]) -> str:
    result: str = ""

    seed = input[0].split(": ")[1]
    # In the input file, pw_start is 1-indexed. Convert to 0-indexed.
    pw_start = int(input[1].split(": ")[1]) - 1
    pw_length = int(input[2].split(": ")[1])

    growing_seed = seed

    copy_idx = 0
    copy_len = 1

    while len(growing_seed) < pw_start + pw_length:
        copy_str = growing_seed[copy_idx : copy_idx + copy_len]
        growing_seed = growing_seed + copy_str[::-1]
        # print(growing_seed)
        copy_idx += 1
        copy_len += 1

    print(growing_seed)

    result = growing_seed[pw_start : pw_start + pw_length]

    return result


def part2(input: list[str]) -> str:
    result: str = ""

    seed = input[0].split(": ")[1]
    # In the input file, pw_start is 1-indexed. Convert to 0-indexed.
    pw_start = int(input[1].split(": ")[1]) - 1 + 100_000_000_000_000
    pw_length = int(input[2].split(": ")[1])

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
    input = ["Seed: 0123456789", "Password start: 60", "Password length: 8"]
    result = part1(input)
    print(result)
    # main()
# endregion
