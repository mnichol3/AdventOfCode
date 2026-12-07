"""Advent of Code 2026 - Day 05 Parts 1 and 2."""
from itertools import product
import re
from pathlib import Path


BUTTONS = re.compile(
    r"""
    \[
    (?:
        (?P<append>\d+)                 # [A]
      | \*(?P<mul>\d+)                  # [*A]
      | /(?P<div>\d+)                   # [/A]
      | (?P<src>\d+)->(?P<dst>\d+)      # [A->B]
      | (?P<oct>oct)                    # [oct]
      | (?P<bksp>bksp)                  # [bksp]
    )
    \]
""", re.VERBOSE
)


def replace(base: int, src: int, dst: int) -> int:
    """Replace all instanced of `src` in `dest`.

    Ex:
    >>> replace(101, 1, 8)
    808
    """
    return int(str(base).replace(str(src), str(dst)))


def press_button(num: int, button: dict) -> int:
    """Execute a button press.

    Yes its ugly leave me alone.
    """
    if "src" in button:
        return replace(num, button["src"], button["dst"])

    (key, val), = button.items()

    if key == "append":
        return int(val) if num == 0 else int(f"{num}{val}")
    if key == "mul":
        return num * int(val)
    if key == "div":
        return num // int(val)
    if key == "oct":
        return int(f"{num:o}")
    if key == "bksp":
        return 0 if len(str(num)) == 1 else int(str(num)[:-1])

    return 0


class Solution:
    """Advent of Code 2026 - Day 05: Rhythmic Factory."""

    @classmethod
    def read_input(cls) -> str:
        """Read puzzle input and return as a string.

        Returns
        -------
        str
        """
        f_path = Path(__file__).parent / "input" / "input_05.txt"
        return Path(f_path).read_text(encoding="utf-8").strip()

    @classmethod
    def part_1(cls, inp: str) -> int:
        """Solution to Part 1.

        Parameters
        ----------
        inp: str
            Puzzle input.

        Returns
        -------
        int
            Puzzle solution.

        Breakdown
        ---------
        TODO
        """
        parts = [
            {k: v for k, v in m.groupdict().items() if v}
            for m in BUTTONS.finditer(inp)
        ]

        seen = set()

        for n in range(4):
            for combo in product(parts, repeat=n):
                curr = 0

                for button in combo:
                    curr = press_button(curr, button)

                seen.add(curr)

        return sum(seen)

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
        The screen can only show 0 to 9999, so there are at most 10,000 values
        to reach. Start at 0, press every button from every value you've
        reached, and add each new value to the set. When a round turns up
        nothing new, you've found everything, and the number of presses
        doesn't matter.
        """
        parts = [
            {k: v for k, v in m.groupdict().items() if v}
            for m in BUTTONS.finditer(inp)
        ]

        limit = 9999  # Number can have at most 4 digits
        seen = {0}
        frontier = [0]
        while frontier:
            nxt = []
            for num in frontier:
                for button in parts:
                    new = press_button(num, button)
                    if new > limit:
                        continue
                    if new not in seen:
                        seen.add(new)
                        nxt.append(new)

            frontier = nxt

        return sum(seen)


if __name__ == "__main__":
    puzzle_input = Solution.read_input()

    print(f"Solution to part 1: {Solution.part_1(puzzle_input)}")
    print(f"Solution to part 2: {Solution.part_2(puzzle_input)}")
