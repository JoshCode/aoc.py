def part1(input: list[str]) -> int:
    result: int = 0
    
    solutions: list[int] = []
    
    for line in input:
        solvable = False
        
        for size in range(1, len(line)+1):
            parts = [line[i:i+size] for i in range(0, len(line), size)]
            solvable = solve_overlay(parts)
            
            if solvable:    
                # print(f"size: {size} [")
                # print_list(parts)
                # print(f"]: {solvable} - {pattern}")
                # print()
                solutions.append(size)
                break
        
        if not solvable:
            raise AssertionError

    result = sum(solutions)

    return result


def part2(input: list[str]) -> int:
    result: int = 0
    
    
    barcode = ""
    
    for line in input:
        barcode += line
    
    solvable = False
    
    for size in range(1, len(barcode)+1):
        parts = [barcode[i:i+size] for i in range(0, len(barcode), size)]
        solvable = solve_overlay(parts)
        
        if solvable:    
            # print(f"size: {size} [")
            # print_list(parts)
            # print(f"]: {solvable} - {pattern}")
            # print()
            result = size
            break
    
    if not solvable:
        raise AssertionError

    return result


def solve_overlay(parts: list[str]) -> bool:
    pattern = parts[0]
    
    solvable = True
    
    for part in parts[1:]:
        for i, char in enumerate(part):
            # print(f"Consider: {char}")
            if char == "?":
                continue
            
            if pattern[i] == "?":
                pattern = pattern[:i] + char + pattern[i+1:]
                continue
            
            if pattern[i] == char:
                continue
            
            solvable = False
            break
        
        if not solvable:
            break
    
    return solvable


def print_list(list: list[str]):
    for row in list:
        print(f"  {row}")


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
