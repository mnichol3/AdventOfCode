"""Advent of Code 2026 - Day 04 Parts 1 and 2."""
from pathlib import Path


class Solution:
    """Advent of Code 2026 - Day 04: Perilous Pier."""

    @classmethod
    def read_input(cls) -> list[str]:
        """Read puzzle input and return as a list of strings.

        Returns
        -------
        list[str]
        """
        f_path = Path(__file__).parent / "input" / "input_04.txt"
        return Path(f_path).read_text(encoding="utf-8").splitlines()

    @classmethod
    def part_1(cls, inp: list[str]) -> int:
        """Solution to Part 1.

        Count the number of instructions required to produce the barcodes.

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
        See `Solution.solve_code()` breakdown section.
        """
        return sum(Solution.solve_code(code) for code in inp)

    @classmethod
    def part_2(cls, inp: list[str]) -> int:
        """Solution to Part 2.

        Count the number of instructions required to produce one single
        barcodes consisting of all lines in the input file.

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
        I didn't think this was actually going to work, but joining the list
        of barcodes in the input and feeding it to the Part 1 solution was
        1) correct, and 2) wasn't a massive performance hit. So yeah. Neat.
        """
        return Solution.solve_code("".join(inp))

    @classmethod
    def solve_code(cls, code: str) -> int:
        """
        Compute the minimum size of the sequence needed to create the barcode.

        Parameters
        ----------
        code : str
            Barcode.

        Returns
        -------
        int
            Length of the sequence.

        Breakdown
        ---------
        For this puzzle, we have a printer that prints repeating sequences of
        characters to produce a desired barcode.

        Each sequence has length `p`, so each character in the sequences with
        position `i` gets the character `i mod p`.

        A length `p` is valid if, for every remainder `r`, all the non-"?"
        characters at positions `r, r+p, r+2p, ...` are the same.
        """
        n = len(code)

        for p in range(1, n + 1):
            valid = True
            for r in range(p):
                known = {c for c in code[r::p] if c != "?"}
                if len(known) > 1:
                    valid = False
                    break
            if valid:
                return p

        return max(n, 1)


if __name__ == "__main__":
    puzzle_input = Solution.read_input()

    print(f"Solution to part 1: {Solution.part_1(puzzle_input)}")
    print(f"Solution to part 2: {Solution.part_2(puzzle_input)}")
