import argparse
import subprocess
from pathlib import Path


def test_command() -> bool:
    try:
        result = subprocess.run(
            ["aoc", "--version"],
            capture_output=True,
            check=False,
        )
        return result.returncode == 0
    except FileNotFoundError:
        return False


def main() -> None:
    if not test_command():
        print("The 'aoc' command is not available. Please install it first.")
        return

    parser = argparse.ArgumentParser(prog="AoC downloader")
    parser.add_argument("--path", required=False)
    parser.add_argument("--year", required=True)
    parser.add_argument("--day", required=False)

    args = parser.parse_args()

    year = args.year
    if not args.path:
        args.path = f"./{year}/data"
    path = Path(args.path)
    day = args.day

    path.mkdir(parents=True, exist_ok=True)

    if day:
        days = [day]
    else:
        days = (
            [i for i in range(1, 26)]
            if year not in ["2025", "2026"]
            else [i for i in range(1, 13)]
        )

    for day in days:
        input_file = f"day{day:02}-input.txt"
        example_file = f"day{day:02}-example.txt"
        puzzle_file = f"day{day:02}.puzzle.md"

        input_file = (path / input_file).absolute()
        example_file = (path / example_file).absolute()
        puzzle_file = (path / puzzle_file).absolute()

        # print(input_file)
        # print(puzzle_file)
        # continue

        if input_file.exists():
            print(f"{input_file} exists")
        else:
            subprocess.run(
                [
                    "aoc",
                    "download",
                    "--year",
                    year,
                    "--day",
                    str(day),
                    "--input-only",
                    "--input-file",
                    input_file,
                ],
                check=False,
            )
        if puzzle_file.exists():
            print(f"{puzzle_file} exists")
        else:
            subprocess.run(
                [
                    "aoc",
                    "download",
                    "--year",
                    year,
                    "--day",
                    str(day),
                    "--puzzle-only",
                    "--puzzle-file",
                    puzzle_file,
                ],
                check=False,
            )
        if example_file.exists():
            print(f"{example_file} exists")
        else:
            example_file.touch()


if __name__ == "__main__":
    main()
