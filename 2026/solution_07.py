"""Advent of Code 2026 - Day 07 Parts 1 and 2."""
import re
from pathlib import Path
from typing import Any

PATTERN = re.compile(
    r"^(?P<name>\w+) is "
    r"(?:"
    r"at (?P<x>[+-]?\d+),(?P<y>[+-]?\d+)"
    r"|(?P<dx>[+-]?\d+),(?P<dy>[+-]?\d+) from (?P<ref>\w+)"
    r"|between (?P<a>\w+) and (?P<b>\w+)"
    r")$"
)


class Solution:
    """Advent of Code 2026 - Day 07: Lava Flows."""

    @classmethod
    def read_input(cls) -> dict[str, tuple]:
        """Read puzzle input and return as a list of strings.

        Returns
        -------
        list[str]
        """
        f_path = Path(__file__).parent / "input" / "input_07.txt"
        lines = Path(f_path).read_text(encoding="utf-8").strip().splitlines()

        instructions = {}
        for line in lines:
            m = PATTERN.match(line)

            if m is None:
                raise ValueError(f"unrecognised line: {line!r}")

            if m["x"] is not None:
                instructions[m["name"]] = ("at", int(m["x"]), int(m["y"]))
            elif m["ref"] is not None:
                instructions[m["name"]] = (
                    "from",  m["ref"], int(m["dx"]), int(m["dy"]))
            else:
                instructions[m["name"]] = ("between", m["a"], m["b"])

        return instructions

    @classmethod
    def part_1(cls, instructions: dict[str, tuple]) -> tuple[int, int]:
        """Solution to Part 1.

        Parameters
        ----------
        instructions: dict[str, tuple]
            Parsed puzzle input.

        Returns
        -------
        tuple[int, int]
            Puzzle solution.

        Breakdown
        ---------
        I treated this as a lookup-and-resolve problem. Store every instruction
        by name in a dict, then work out the instructions relevant to the
        location of the target. We are warned that there are instructions
        irrelevant to the path to our target, so we want to ignore those.
        If we start at the target and work backwards, we can avoid unneeded
        computations.

        1. Parse the input and save the instruction location as a dictionary
           key with its value the rest of the instruction.
        2. Keep a stack of location names that need to be resolved. If any
           location is depends on hasn't been resolved yet, push those on to
           the stack first.
        3. Once all a location's dependencies are known, compute that location
           and pop it off the stack.

        For the given example:
            A is at 10606,13707
            B is +17,-161 from A
            C is -91,+60 from D
            E is at 10379,13888
            G is +0,-0 from H
            SHOVEL is between F and C
            F is at 9960,13817
            D is between E and B

        We start at SHOVEL, which depends on F and C:
        - Add SHOVEL to the stack.
        - SHOVEL is between F and C, so we must solve for those.
        - Add F and C to the stack.
        - F's absolute position is known (9960, 13817), so add it to the
          position dictionary.
        - C's position is known only relative to D. Push D to the stack.
        - D's position is known only relative to E and B.
          Push E and B to the stack.
        - B's position is known only relative to A. Push A to the stack.

        The stack is now:
            ['SHOVEL', 'F', 'C', 'D', 'E', 'B', 'A']

        - A: A's absolute position is known. Add it to the position dict and
          pop it from the stack.
        - B: B's position is now known (we know A). Add it to the position dict
          and pop it from the stack.
        - E: E's absolute position is known. Add it to the position dict and
          pop it from the stack.
        - D: Since we know the positions of E and B, we find D's position, add
          it to the position dict and pop it from the stack.
        - C: Since we know D's position, we find C's position, add it to the
          position dict and pop it from the stack.
        - F: F's absolute position was given; add it to the position dict
          and pop it from the stack.
        - SHOVEL: We know the absolute positions of all over locations,
          including the two needed to find SHOVEL (F and C).
        """
        target = "SHOVEL"

        pos = {}
        stack = [target]

        while stack:
            name = stack[-1]

            if name in pos:
                stack.pop()
                continue

            instr = instructions[name]
            missing = [d for d in get_path(instr) if d not in pos]
            if missing:
                stack.extend(missing)
                continue

            if instr[0] == "at":
                pos[name] = (instr[1], instr[2])
            elif instr[0] == "from":
                x, y = pos[instr[1]]
                pos[name] = (x + instr[2], y + instr[3])
            else:
                ax, ay = pos[instr[1]]
                bx, by = pos[instr[2]]
                pos[name] = ((ax + bx) / 2, (ay + by) / 2)

            stack.pop()

        tgt_x, tgt_y = pos[target]

        return int(tgt_x), int(tgt_y)

    @classmethod
    def part_2(cls, instructions: dict[str, tuple]) -> tuple[int, int]:
        """Solution to Part 2.

        Find the coordinate of the X.

        Parameters
        ----------
        instructions: dict[str, tuple]
            Parsed puzzle input.

        Returns
        -------
        tuple[int, int]
            Puzzle solution.

        Breakdown
        ---------
        We need to resolve all locations in order to try to get to X.
        """
        target = "X"


def get_path(instr: tuple[Any]) -> list[Any]:
    """Get path components from a path instruction.

    If `instr` is not a path instruction, return an empty list.
    """
    if instr[0] == "at":
        return []

    if instr[0] == "from":
        return [instr[1]]

    return [instr[1], instr[2]]


if __name__ == "__main__":
    puzzle_input = Solution.read_input()

    print(f"Solution to part 1: {Solution.part_1(puzzle_input)}")
    print(f"Solution to part 2: {Solution.part_2(puzzle_input)}")
