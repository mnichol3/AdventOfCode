"""Advent of Code 2026 - Day 08 Parts 1 and 2."""
from math import isqrt
from pathlib import Path


class Solution:
    """Advent of Code 2026 - Day 08: Word Pass."""

    @classmethod
    def read_input(cls) -> list[str]:
        """Read puzzle input and return as a list of strings.

        Returns
        -------
        list[str]
        """
        f_path = Path(__file__).parent / "input" / "input_08.txt"
        lines = Path(f_path).read_text(encoding="utf-8").splitlines()

        return [x.split(":")[-1].strip() for x in lines]

    @classmethod
    def part_1(cls, inp: list[str]) -> str:
        """Solution to Part 1.

        Generate the password.

        Parameters
        ----------
        inp: list[str]
            Puzzle input.

        Returns
        -------
        str
            Puzzle solution (the password).

        Breakdown
        ---------
        Naive algorithm, simple and to the point.
        """
        pwd = inp[0]
        pwd_start = int(inp[1]) - 1
        pwd_len = int(inp[2])

        i = 0
        n = 1
        while True:
            pwd += pwd[i:i+n][::-1]
            i += 1
            n += 1

            if len(pwd) >= pwd_start + pwd_len + 1:
                break

        return pwd[pwd_start:pwd_start+pwd_len]

    @classmethod
    def part_2(cls, inp: list[str]) -> str:
        """Solution to Part 2.

        Generate the password of length `Password length` + 10e13.

        Parameters
        ----------
        inp: list[str]
            Puzzle input.

        Returns
        -------
        str
            Puzzle solution (the password).

        Breakdown
        ---------
        Each step `n` adds `(n * (n+1)) / 2` characters to the seed.

        Step 1:
            (1 * (1 + 1)) / 2 = 1

            Add 1 char:
                            v
                abcde -> abcdea
                ^

        Step 2:
            (2 * (2 + 1)) / 2 = 3

            Add 3 chars:
                              vvv
                abcde -> abcdeacb  (Note the added chars are not in order)
                ^^^

        etc...

        For password `p`, we can solve for the step we're in:
            n(n + 1) / 2 = p
            n(n + 1) = 2p
            n^2 + n - 2p = 0
            n = (-1 + sqrt(1 + 8p)) / 2  # quadratic formula, positive root

        H/t u/POGtastic on the AoC subreddit for the hint.
        """
        seed = inp[0]
        pwd_start = int(inp[1]) + 10e13
        pwd_len = int(inp[2])

        seed_len = len(seed)
        chars = []

        for i in range(pwd_len):
            p = int(pwd_start + i)

            while p > seed_len:
                # position among the appended letters
                pos = p - seed_len

                n = (isqrt(8 * pos + 1) - 1) // 2

                if n * (n + 1) // 2 < pos:
                    n += 1

                # k-th letter added in step n (1-based)
                k = pos - n * (n - 1) // 2

                # Step n copies positions n..2n-1 in reverse,
                # so its k-th letter comes from position 2n - k.
                p = 2 * n - k

            chars.append(seed[p - 1])

        return "".join(chars)


if __name__ == "__main__":
    puzzle_input = Solution.read_input()

    print(f"Solution to part 1: {Solution.part_1(puzzle_input)}")
    print(f"Solution to part 2: {Solution.part_2(puzzle_input)}")
