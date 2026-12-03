"""Advent of Code 2026 - Day 03 Parts 1 and 2."""
from pathlib import Path


class Solution:
    """Advent of Code 2026 - Day 03: Foggy Forest."""

    @classmethod
    def read_input(cls) -> list[str]:
        """Read puzzle input and return as a list of strings.

        Returns
        -------
        list[str]
        """
        f_path = Path(__file__).parent / "input" / "input_03.txt"
        return Path(f_path).read_text(encoding="utf-8").splitlines()

    @classmethod
    def part_1(cls, inp: list[str]) -> int:
        """Solution to Part 1.

        Count the number of squares contained by the map.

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
        This is a brute-force solution, its is ugly but it works.

        We need to count the number of squares the map contains, where "#"
        characters are the possible corners.

        We start by iterating over the 2-D array to find the (row, col)
        coordinates of each "#" character.

        The squares are axis-aligned, so each square has a top-left corner of
        `(r, c)` and side length of s >= 1. The 4 corners of the
        square are:
            (r, c): top-left
            (r, c + s): top-right
            (r + s, c): bottom-left
            (r + s, c + s): bottom-right

        Since each square has exactly one top-left corner, counting squares
        by top-left corners ensures they're only counted once.
        """
        total = 0

        # Get the (row, col) indices of all corners
        corners = {
            (r, c) for r, row in enumerate(inp)
            for c, ch in enumerate(row) if ch == "#"
        }

        # Top left corner
        for r1, c1 in corners:
            # Top right corner
            for r2, c2 in corners:
                dr = r2 - r1
                dc = c2 - c1

                # Since we're looking for squares, dr and dc (width and height)
                # must be equal
                if dr != dc or not (dc > 0 and dr > 0):
                    continue

                if (
                    (r1, c1 + dc) in corners  # top-right
                    and (r1 + dr, c1) in corners  # bottom-left
                    and (r1 + dr, c1 + dc) in corners  # bottom-right
                ):
                    total += 1

        return total

    @classmethod
    def part_2(cls, inp: list[str]) -> int:
        """Solution to Part 2.

        Count the number of rotated squares contained by the map.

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
        Every square is visited once; walk its edges as:

            p -> p+v -> p+v+u -> p+u,

        with u = v rotated 90 degrees.

        Of a square's four edge vectors, exactly one has dx > 0 and dy >= 0,
        so restricting v to that quadrant (with the start corner p fixed by v)
        counts each square exactly once.

        Basically try every possible combination of vertices that form the top
        edge of the square, then check for the existence of the bottom-left
        and bottom-right vertices.
        """
        total = 0

        # Get the (row, col) indices of all corners
        corners = {
            (r, c) for r, row in enumerate(inp)
            for c, ch in enumerate(row) if ch == "#"
        }

        for r1, c1 in corners:
            for r2, c2 in corners:
                dr = r2 - r1
                dc = c2 - c1

                if not (dc > 0 and dr >= 0):
                    continue

                # u = v rotated 90 degrees: (dr, dc) -> (dc, -dr)
                if (
                    (r2 + dc, c2 - dr) in corners
                    and (r1 + dc, c1 - dr) in corners
                ):
                    total += 1

        return total


if __name__ == "__main__":
    puzzle_input = Solution.read_input()

    print(f"Solution to part 1: {Solution.part_1(puzzle_input)}")
    print(f"Solution to part 2: {Solution.part_2(puzzle_input)}")
