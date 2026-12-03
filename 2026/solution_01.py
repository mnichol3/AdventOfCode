"""Advent of Code 2026 - Day 01 Parts 1 and 2."""
import math
from collections import Counter
from pathlib import Path


class Solution:
    """Advent of Code 2026 - Day 01: Dusty Shed."""

    @classmethod
    def read_input(cls) -> list[str]:
        """Read puzzle input and return as a list of strings.

        Returns
        -------
        list[str]
        """
        f_path = Path(__file__).parent / "input" / "input_01.txt"
        return Path(f_path).read_text(encoding="utf-8").splitlines()

    @classmethod
    def part_1(cls, inp: list[str]) -> int:
        """Solution to Part 1.

        Find the product of the 3 most common IDs (integers) in the given list.

        Parameters
        ----------
        inp: list[str]
            Puzzle input.

        Returns
        -------
        int
           Product of the 3 most common IDs.

        Breakdown
        ---------
        1. Use `collections.Counter` to get counts of every element in the
           input list. The elements are sorted in descending order
           by frequency.
        2. Take the product of the 3 most common elements.
        """
        counts = Counter([int(x) for x in inp])

        return math.prod([x[0] for x in counts.most_common(3)])

    @classmethod
    def part_2(cls, inp: list[str]) -> int:
        """Solution to Part 2.

        Find the product of the 3 least most common IDs (integers)
        in the given list.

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
        1. Use `collections.Counter` to get counts of every element in the
           input list. The elements are sorted in descending order
           by frequency.
        2. Take the product of the 3 least common elements (last 3 elements
           in the `counts` list).
        """
        counts = Counter([int(x) for x in inp])

        return math.prod([x[0] for x in counts.most_common()[-3:]])


if __name__ == "__main__":
    puzzle_input = Solution.read_input()

    print(f"Solution to part 1: {Solution.part_1(puzzle_input)}")
    print(f"Solution to part 2: {Solution.part_2(puzzle_input)}")
