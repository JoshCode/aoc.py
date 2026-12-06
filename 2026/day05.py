import re
from dataclasses import dataclass
from itertools import product


def part1(input: list[str]) -> int:
    result: int = 0
    
    instructions = input[0].split(" ")
    instructions = [x[1:-1] for x in instructions]
    buttons = parse(instructions)
    
    button_permutations: set[tuple[Button,...]] = set()
    button_permutations.add(())
    
    for i in range (1, 4):
        new_perms = product(buttons, repeat=i)
        for p in new_perms:
            button_permutations.add(p)
    
    print(len(button_permutations))

    numbers: dict[int, list[tuple[Button,...]]] = {}
    
    for c in button_permutations:
        num = int(eval(c))
        if num in numbers:
            numbers[num].append(c)
        else:
            numbers[num] = [c]
                
    # print("Done")
    result = sum(numbers.keys())

    return result

def part2(input: list[str]) -> int:
    result: int = 0
    
    instructions = input[0].split(" ")
    instructions = [x[1:-1] for x in instructions]
    buttons = parse(instructions)
    
    prev_reachable_numbers = 0
    reachable_numbers = {0}
    
    while len(reachable_numbers) != prev_reachable_numbers:
        print(len(reachable_numbers))
        prev_reachable_numbers = len(reachable_numbers)
        
        new_reachable_numbers: set[int] = set()
        for number in reachable_numbers:
            for button in buttons:
                new_number = int(eval2((button,), str(number)))
                new_reachable_numbers.add(new_number)
                
        reachable_numbers = reachable_numbers.union(new_reachable_numbers)
                
    print(f"Total reachable numbers: {len(reachable_numbers)}")
    result = sum(reachable_numbers)

    return result


append_pattern = re.compile(r"(?P<v>\d)")
multiply_pattern = re.compile(r"\*(?P<v>\d)")
divide_pattern = re.compile(r"/(?P<v>\d)")
replace_pattern = re.compile(r"(?P<f>\d)->(?P<t>\d)")
octal_pattern = re.compile(r"oct")
backspace_pattern = re.compile(r"bksp")

def parse(input: list[str]) -> set['Button']:
    result: set[Button] = set()
    for b in input:
        if (m := append_pattern.fullmatch(b)):
            v = int(m.groupdict()["v"])
            result.add(Append(v))
        elif (m := multiply_pattern.fullmatch(b)):
            v = int(m.groupdict()["v"])
            result.add(Multiply(v))
        elif (m := divide_pattern.fullmatch(b)):
            v = int(m.groupdict()["v"])
            result.add(Divide(v))
        elif (m := replace_pattern.fullmatch(b)):
            f = int(m.groupdict()["f"])
            t = int(m.groupdict()["t"])
            result.add(Replace(f, t))
        elif (m := octal_pattern.fullmatch(b)):
            result.add(Octal())
        elif (m := backspace_pattern.fullmatch(b)):
            result.add(Backspace())
        else:
            raise ValueError
    return result


def eval(input: tuple['Button',...]) -> str:
    display: str = "0"
    for i, b in enumerate(input):
        match b:
            case Append(v):
                if display == "0":
                    display = str(v)
                else:
                    display = display + str(v)
            case Multiply(v):
                num = int(display)
                num *= v
                display = str(num)
            case Divide(v):
                num = int(display)
                num = int(num / v)
                display = str(num)
            case Replace(f, t):
                display = display.replace(str(f), str(t))
            case Octal():
                num = int(display)
                # Set display to octal representation (need to cut off the initial '0o')
                display = str(oct(num))[2:]
            case Backspace():
                display = display[:-1]
                if len(display) == 0:
                    display = "0"
            case x:
                raise ValueError(f"Unsupported operation: {x} at position {i}")
    return display


def eval2(input: tuple['Button',...], starting_display: str = "0") -> str:
    display: str = starting_display
    for i, b in enumerate(input):
        old_display = display
        
        match b:
            case Append(v):
                if display == "0":
                    display = str(v)
                else:
                    display = display + str(v)
            case Multiply(v):
                num = int(display)
                num *= v
                display = str(num)
            case Divide(v):
                num = int(display)
                num = int(num / v)
                display = str(num)
            case Replace(f, t):
                display = display.replace(str(f), str(t))
            case Octal():
                num = int(display)
                # Set display to octal representation (need to cut off the initial '0o')
                display = str(oct(num))[2:]
            case Backspace():
                display = display[:-1]
                if len(display) == 0:
                    display = "0"
            case x:
                raise ValueError(f"Unsupported operation: {x} at position {i}")
            
        if len(display) > 4:
            display = old_display
    return display


@dataclass(frozen=True)
class Button:
    pass

@dataclass(frozen=True)
class Append(Button):
    v: int

@dataclass(frozen=True)
class Multiply(Button):
    v: int

@dataclass(frozen=True)
class Divide(Button):
    v: int

@dataclass(frozen=True)
class Replace(Button):
    f: int
    t: int

@dataclass(frozen=True)
class Octal(Button):
    pass

@dataclass(frozen=True)
class Backspace(Button):
    pass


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

# region Previous attempts
def part2_attempt1(input: list[str]) -> int:
    result: int = 0
    
    instructions = input[0].split(" ")
    instructions = [x[1:-1] for x in instructions]
    buttons = parse(instructions)
    
    # append_buttons = set(filter(lambda x: type(x) is Append, buttons))
    
    button_permutations: set[tuple[Button,...]] = set()
    
    i = 0
    prev_reachable_numbers = 0
    reachable_numbers = {0}
    numbers: dict[int, list[tuple[Button,...]]] = {}
    
    # Treat numbers as nodes.
    # Create list of reachable numbers by 1 action (only the Append)
    # Then, for every reachable number, evaluate every action. Add to reachable numbers
    # Repeat until reachable numbers does not grow anymore
    
    while len(reachable_numbers) != prev_reachable_numbers:
        print(len(reachable_numbers))
        prev_reachable_numbers = len(reachable_numbers)
        i += 1
        
        new_perms = product(buttons, repeat=i)
        new_perms = filter(lambda x: type(x[0]) is Append, new_perms)
        for p in new_perms:
            num = int(eval2(p))
            reachable_numbers.add(num)
            # if num in numbers:
            #     numbers[num].append(p)
            # else:
            #     numbers[num] = [p]
        
    result = sum(reachable_numbers)

    return result

# endregion