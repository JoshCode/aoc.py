def part1(input: list[str]) -> int:
    result: int = 0

    grid = [list(row) for row in input]
    trees: set[Tree] = {
        Tree(x, y)
        for y, row in enumerate(grid)
        for x, cell in enumerate(row)
        if cell == "#"
    }
    grid_y = len(grid)
    grid_x = len(grid[0])

    candidate_trees: list[Tree] = [
        t for t in trees if t.x != grid_x - 1 and t.y != grid_y - 1
    ]

    squares: set[frozenset[Tree]] = set()

    for t1 in candidate_trees:
        for t2 in trees:
            # We only consider trees that are on the same x, but greater y
            # or on the same y, but greater x
            if not ((t1.x == t2.x and t2.y > t1.y) or (t1.y == t2.y and t2.x > t1.x)):
                continue
            if t1.x == t2.x:
                sq_size = t2.y - t1.y
                t3 = Tree(t1.x + sq_size, t1.y)
            elif t1.y == t2.y:
                sq_size = t2.x - t1.x
                t3 = Tree(t1.x, t1.y + sq_size)
            else:
                raise AssertionError()

            t4 = Tree(t1.x + sq_size, t1.y + sq_size)

            square = frozenset((t1, t2, t3, t4))
            if t3 in trees and t4 in trees and square not in squares:
                squares.add(square)

    square_count = len(squares)
    print(f"{square_count=}")
    result = square_count
    return result


def part2(input: list[str]) -> int:
    result: int = 0

    grid = [list(row) for row in input]
    trees: set[Tree] = {
        Tree(x, y)
        for y, row in enumerate(grid)
        for x, cell in enumerate(row)
        if cell == "#"
    }
    grid_y = len(grid)
    grid_x = len(grid[0])

    candidate_trees: list[Tree] = [
        t for t in trees if t.x != grid_x - 1 and t.y != grid_y - 1
    ]

    # square_count = 0
    squares: set[frozenset[Tree]] = set()

    for t1 in candidate_trees:
        for t2 in trees:
            # We only consider trees that are to the right and/or below
            if t2.y < t1.y or t2.x < t1.x or t1 is t2:
                continue

            x_dist = t2.x - t1.x
            y_dist = t2.y - t1.y

            t3 = Tree(t2.x, t2.y)
            t3.x -= y_dist
            t3.y += x_dist

            t4 = Tree(t3.x, t3.y)
            t4.x -= x_dist
            t4.y -= y_dist

            square = frozenset((t1, t2, t3, t4))
            if t3 in trees and t4 in trees and square not in squares:
                squares.add(square)

    square_count = len(squares)
    print(f"{square_count=}")
    result = square_count
    return result


from dataclasses import dataclass  # noqa: E402


@dataclass
class Tree:
    x: int
    y: int

    def __hash__(self) -> int:
        return (self.x, self.y).__hash__()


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
