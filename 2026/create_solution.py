"""Generate an Advent of Code solution file."""
import argparse
from datetime import date
from pathlib import Path

TEMPLATE = '''"""Advent of Code {year} - Day {day_number} Parts 1 and 2."""
from pathlib import Path


class Solution:
    """Advent of Code {year} - Day {day_number}: TODO title."""

    @classmethod
    def read_input(cls) -> list[str]:
        """Read puzzle input and return as a list of strings.

        Returns
        -------
        list[str]
        """
        f_path = Path(__file__).parent / "input" / "input_{day_number}.txt"
        return Path(f_path).read_text(encoding="utf-8").splitlines()

    @classmethod
    def part_1(cls, inp: list[str]) -> int:
        """Solution to Part 1.

        Parameters
        ----------
        inp: list[str]
            Puzzle input.

        Returns
        -------
        int
            Puzzle solution.

        Breakdown
        ---------
        TODO
        """
        return 0

    @classmethod
    def part_2(cls, inp: list[str]) -> int:
        """Solution to Part 2.

        Parameters
        ----------
        inp: list[str]
            Puzzle input.

        Returns
        -------
        int
            Puzzle solution.

        Breakdown
        ---------
        TODO
        """
        return 0


if __name__ == "__main__":
    puzzle_input = Solution.read_input()

    print(f"Solution to part 1: {{Solution.part_1(puzzle_input)}}")
    print(f"Solution to part 2: {{Solution.part_2(puzzle_input)}}")
'''


def parse_args() -> argparse.Namespace:
    """Parse and return command line arguments."""
    def padded_num(n: str) -> str:
        return n.zfill(2)

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "day_num",
        type=padded_num,
        help="Advent calendar day number.",
    )
    parser.add_argument(
        "-y",
        "--year",
        dest="year",
        type=str,
        default=str(date.today().year),  # noqa: DTZ011
        help="AoC calendar year. Default is system current year."
    )

    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    day_num = args.day_num

    root_dir = Path(__file__).parent.resolve()
    f_path = root_dir / f"solution_{day_num}.py"

    with open(f_path, "w", encoding="utf-8") as f:
        f.write(TEMPLATE.format(day_number=day_num, year=args.year))
