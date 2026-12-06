import copy
import math
import re


def part1(input: list[str]) -> int:
    result: int = 0

    c: dict[int, set[int]] = {}
    parse_pattern = re.compile(r"^(?P<f>\d+)-(?P<t>[\d,]+)$")

    for row in input:
        m = parse_pattern.match(row)
        assert m
        groups = m.groupdict()
        f = int(groups["f"])
        t_str = groups["t"]
        ts = {int(x) for x in t_str.split(",")}

        if f in c:
            c[f] = c[f].union(ts)
        else:
            c[f] = ts

        for t in ts:
            if t in c:
                c[t] = c[t].union({f})
            else:
                c[t] = {f}

    corners = dict(filter(lambda x: len(x[1]) == 2, c.items()))
    edges = dict(filter(lambda x: len(x[1]) == 3, c.items()))
    center = dict(filter(lambda x: len(x[1]) == 4, c.items()))

    assert len(corners) + len(edges) + len(center) == len(c)

    size = int(math.sqrt(len(c)))
    grid: list[list[int]] = [[-1 for _ in range(size)] for _ in range(size)]
    placed_numbers: set[int] = set()

    # Seed the first corner
    cell = next(iter(corners.keys()))
    grid[0][0] = cell
    placed_numbers.add(cell)

    # Calculate the top row
    for i in range(size):
        if i == 0:
            continue
        prev_cell = grid[0][i - 1]

        candidate_cells = edges
        if i == size - 1:
            candidate_cells = corners

        candidate_cells = filter(
            lambda x: prev_cell in x[1] and x[0] not in placed_numbers,
            candidate_cells.items(),
        )

        cell = next(candidate_cells)

        grid[0][i] = cell[0]
        placed_numbers.add(cell[0])

    # Calculate the right column
    last_idx = size - 1
    for i in range(size):
        if i == 0:
            continue
        prev_cell = grid[i - 1][last_idx]

        candidate_cells = edges
        if i == size - 1:
            candidate_cells = corners

        candidate_cells = filter(
            lambda x: prev_cell in x[1] and x[0] not in placed_numbers,
            candidate_cells.items(),
        )

        cell = next(candidate_cells)

        grid[i][last_idx] = cell[0]
        placed_numbers.add(cell[0])

    # Calculate the bottom row
    last_idx = size - 1
    for i in range(size - 1, -1, -1):
        if i == size - 1:
            continue
        prev_cell = grid[last_idx][i + 1]

        candidate_cells = edges
        if i == 0:
            candidate_cells = corners

        candidate_cells = filter(
            lambda x: prev_cell in x[1] and x[0] not in placed_numbers,
            candidate_cells.items(),
        )

        cell = next(candidate_cells)

        grid[last_idx][i] = cell[0]
        placed_numbers.add(cell[0])

    # Calculate the left column
    last_idx = size - 1
    for i in range(size - 1, 0, -1):
        if i == size - 1:
            continue
        prev_cell = grid[i + 1][0]

        candidate_cells = edges
        if i == 0:
            candidate_cells = corners

        candidate_cells = filter(
            lambda x: prev_cell in x[1] and x[0] not in placed_numbers,
            candidate_cells.items(),
        )

        cell = next(candidate_cells)

        grid[i][0] = cell[0]
        placed_numbers.add(cell[0])

    # print(grid_to_str(grid))

    # Calculate the middle
    for i in range(1, size - 1):
        for j in range(1, size - 1):
            adj_left = grid[i][j - 1]
            adj_top = grid[i - 1][j]

            candidate_cells = center
            candidate_cells = filter(
                lambda x: (
                    adj_left in x[1] and adj_top in x[1] and x[0] not in placed_numbers
                ),
                candidate_cells.items(),
            )

            candidate_cells = dict(candidate_cells)
            assert len(dict(candidate_cells)) == 1
            cell = next(iter(candidate_cells))

            grid[i][j] = cell
            placed_numbers.add(cell)

    # print(grid_to_str(grid))

    return grid[int(size / 2)][int(size / 2)]


def part2(input: list[str]) -> int:
    result: int = 0

    c: dict[int, set[int]] = {}
    parse_pattern = re.compile(r"^(?P<f>\d+)-(?P<t>[\d,]+)$")

    for row in input:
        m = parse_pattern.match(row)
        assert m
        groups = m.groupdict()
        f = int(groups["f"])
        t_str = groups["t"]
        ts = {int(x) for x in t_str.split(",")}

        if f in c:
            c[f] = c[f].union(ts)
        else:
            c[f] = ts

        for t in ts:
            if t in c:
                c[t] = c[t].union({f})
            else:
                c[t] = {f}

    corners = dict(filter(lambda x: len(x[1]) == 2, c.items()))
    edges = dict(filter(lambda x: len(x[1]) == 3, c.items()))
    center = dict(filter(lambda x: len(x[1]) == 4, c.items()))

    assert len(corners) + len(edges) + len(center) == len(c)

    size = int(math.sqrt(len(c)))
    grid: list[list[int]] = [[-1 for _ in range(size)] for _ in range(size)]
    placed_numbers: set[int] = set()

    # Seed the first corner
    cell = next(iter(corners.keys()))
    grid[0][0] = cell
    placed_numbers.add(cell)

    # Calculate the top row
    for i in range(size):
        if i == 0:
            continue
        prev_cell = grid[0][i - 1]

        candidate_cells = edges
        if i == size - 1:
            candidate_cells = corners

        candidate_cells = filter(
            lambda x: prev_cell in x[1] and x[0] not in placed_numbers,
            candidate_cells.items(),
        )

        cell = next(candidate_cells)

        grid[0][i] = cell[0]
        placed_numbers.add(cell[0])

    # Calculate the right column
    last_idx = size - 1
    for i in range(size):
        if i == 0:
            continue
        prev_cell = grid[i - 1][last_idx]

        candidate_cells = edges
        if i == size - 1:
            candidate_cells = corners

        candidate_cells = filter(
            lambda x: prev_cell in x[1] and x[0] not in placed_numbers,
            candidate_cells.items(),
        )

        cell = next(candidate_cells)

        grid[i][last_idx] = cell[0]
        placed_numbers.add(cell[0])

    # Calculate the bottom row
    last_idx = size - 1
    for i in range(size - 1, -1, -1):
        if i == size - 1:
            continue
        prev_cell = grid[last_idx][i + 1]

        candidate_cells = edges
        if i == 0:
            candidate_cells = corners

        candidate_cells = filter(
            lambda x: prev_cell in x[1] and x[0] not in placed_numbers,
            candidate_cells.items(),
        )

        cell = next(candidate_cells)

        grid[last_idx][i] = cell[0]
        placed_numbers.add(cell[0])

    # Calculate the left column
    last_idx = size - 1
    for i in range(size - 1, 0, -1):
        if i == size - 1:
            continue
        prev_cell = grid[i + 1][0]

        candidate_cells = edges
        if i == 0:
            candidate_cells = corners

        candidate_cells = filter(
            lambda x: prev_cell in x[1] and x[0] not in placed_numbers,
            candidate_cells.items(),
        )

        cell = next(candidate_cells)

        grid[i][0] = cell[0]
        placed_numbers.add(cell[0])

    # print(grid_to_str(grid))

    # Calculate the middle
    for i in range(1, size - 1):
        for j in range(1, size - 1):
            adj_left = grid[i][j - 1]
            adj_top = grid[i - 1][j]

            candidate_cells = center
            candidate_cells = filter(
                lambda x: (
                    adj_left in x[1] and adj_top in x[1] and x[0] not in placed_numbers
                ),
                candidate_cells.items(),
            )

            candidate_cells = dict(candidate_cells)
            assert len(dict(candidate_cells)) == 1
            cell = next(iter(candidate_cells))

            grid[i][j] = cell
            placed_numbers.add(cell)

    # print(grid_to_str(grid))

    pos_1 = (11, 20)
    pos_2 = (10, 22)
    pos_3 = (12, 20)
    # pos_1 = (47,30)
    # pos_2 = (29,59)
    # pos_3 = (56,35)

    idx_1 = index_in_grid(grid, 1)
    idx_2 = index_in_grid(grid, 2)
    idx_3 = index_in_grid(grid, 3)
    idx_7 = index_in_grid(grid, 7)

    m_dist_1_2_idx = (idx_1[0] - idx_2[0], idx_1[1] - idx_2[1])
    m_dist_1_2_pos = (pos_1[0] - pos_2[0], pos_1[1] - pos_2[1])

    factor_x = m_dist_1_2_idx[0] / (pos_1[0] - pos_2[0])
    factor_y = m_dist_1_2_idx[1] / (pos_1[1] - pos_2[1])

    m_dist_1_3_idx = (idx_1[0] - idx_3[0], idx_1[1] - idx_3[1])
    m_dist_1_3_pos = (m_dist_1_3_idx[0] * factor_x, m_dist_1_3_idx[1] * factor_y)

    pos_3_calc = (pos_1[0] + m_dist_1_3_pos[0], pos_1[1] + m_dist_1_3_pos[1])

    return 0


def index_in_grid(grid: list[list[int]], value: int):
    idx = (-1, -1)
    for i, row in enumerate(grid):
        try:
            col_idx = row.index(value)
            idx = (i, col_idx)
        except ValueError:
            pass
    return idx


def grid_to_str(grid: list[list[int]]) -> str:
    result: str = ""
    for i in grid:
        for j in i:
            result += f"{j:5}"
        result += "\n"
    return result


# region Input file handling
def main():
    import io
    from pathlib import Path

    # Define the following tuples to easily switch what runs
    # First argument: If this part runs
    # Second argument: Given True on first, if the puzzle input runs on this part
    run_part1 = (False, False)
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
