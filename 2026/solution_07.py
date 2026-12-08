"""Advent of Code 2026 - Day 07 Parts 1 and 2."""
import re
from collections import defaultdict, deque
from fractions import Fraction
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

Equation = tuple[dict[str, Fraction], Fraction]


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

        out = {}
        for line in lines:
            m = PATTERN.match(line)

            if m is None:
                raise ValueError(f"unrecognised line: {line!r}")

            if m["x"] is not None:
                out[m["name"]] = ("at", int(m["x"]), int(m["y"]))
            elif m["ref"] is not None:
                out[m["name"]] = (
                    "from",  m["ref"], int(m["dx"]), int(m["dy"]))
            else:
                out[m["name"]] = ("between", m["a"], m["b"])

        return out

    @classmethod
    def read_input2(cls) -> list[tuple]:
        """Read puzzle input and return as a list of tuples.

        Returns
        -------
        list[tuple]
        """
        f_path = Path(__file__).parent / "input" / "input_07.txt"
        lines = Path(f_path).read_text(encoding="utf-8").strip().splitlines()

        out = []
        for line in lines:
            m = PATTERN.match(line)

            if m["x"] is not None:
                out.append(("at", m["name"], int(m["x"]), int(m["y"])))
            elif m["ref"] is not None:
                out.append(
                    ("from", m["name"], m["ref"], int(m["dx"]), int(m["dy"])))
            else:
                out.append(("between", m["name"], m["a"], m["b"]))

        return out

    @classmethod
    def part_1(cls) -> tuple[int, int]:
        """Solution to Part 1.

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
        def get_path(instr: tuple[Any]) -> list[Any]:
            """Get path components from a path instruction.

            If `instr` is not a path instruction, return an empty list.
            """
            if instr[0] == "at":
                return []

            if instr[0] == "from":
                return [instr[1]]

            return [instr[1], instr[2]]

        instructions = Solution.read_input()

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
    def part_2(cls) -> tuple[int, int]:
        """Solution to Part 2.

        Find the coordinate of the X.

        Returns
        -------
        tuple[int, int]
            Puzzle solution.

        Breakdown
        ---------
        We need to resolve all locations in order to try to get to X.
        This one was hard.
        Convert instructions into systems of equations, row reduce, and solve.
        """
        target = "X"
        instructions = Solution.read_input2()

        comp, names = get_components(instructions, target)
        result: list[Fraction] = []

        for axis in (0, 1):
            done, pivots = gauss_jordan(equations(comp, axis), sorted(names))
            if target not in pivots:
                raise ValueError(f"{target} is not pinned down")

            coeffs, value = done[pivots[target]]
            if len(coeffs) != 1:
                raise ValueError(f"{target} is not pinned down: {coeffs}")

            result.append(value)

        return int(result[0]), int(result[1])


def get_path_pt2(instr: tuple[Any]) -> list[Any]:
    """Get path components from a path instruction.

    If `instr` is not a path instruction, return an empty list.
    """
    if instr[0] == "at":
        return [instr[1]]

    if instr[0] == "from":
        return [instr[1], instr[2]]

    return [instr[1], instr[2], instr[3]]


def get_components(
   instrs: list[tuple],
   target: str
) -> tuple[list[tuple], set[str]]:
    """Collect every instruction connected to `target`.

    Two names are connected if they appear in the same instruction. The
    search follows these links in both directions.

    Parameters
    ----------
    instrs : list of tuple
        All parsed instructions.
    target : str
        The name to start from.

    Returns
    -------
    comp : list of tuple
        The connected instructions, in input order.
    names : set of str
        Every name mentioned by those instructions.
    """
    by_name = defaultdict(list)

    for i, ins in enumerate(instrs):
        for n in get_path_pt2(ins):
            by_name[n].append(i)

    seen_n = {target}
    seen_i = set()
    q = deque([target])

    while q:
        n = q.popleft()
        for i in by_name[n]:
            if i not in seen_i:
                seen_i.add(i)
                for m in get_path_pt2(instrs[i]):
                    if m not in seen_n:
                        seen_n.add(m)
                        q.append(m)

    return [instrs[i] for i in sorted(seen_i)], seen_n


def equations(comp: list[tuple], axis: int) -> list[Equation]:
    """Convert instructions into linear equations for one axis.

    Parameters
    ----------
    comp : list of tuple
        The instructions to convert.
    axis : int
        0 for x-coordinates, 1 for y-coordinates.

    Returns
    -------
    list of Equation
        One sparse equation per instruction:

        - N is at a,b           ->  N = a
        - N is dx,dy from R     ->  N - R = dx
        - N is between A and B  ->  2N - A - B = 0
    """
    eqs = []

    for ins in comp:
        if ins[0] == "at":
            eqs.append(({ins[1]: Fraction(1)}, Fraction(ins[2 + axis])))
        elif ins[0] == "from":
            eqs.append((
                {
                    ins[1]: Fraction(1),
                    ins[2]: Fraction(-1)
                },
                Fraction(ins[3 + axis]))
            )
        else:
            row = defaultdict(Fraction)
            row[ins[1]] += 2
            row[ins[2]] -= 1
            row[ins[3]] -= 1
            eqs.append(({k: v for k, v in row.items() if v}, Fraction(0)))

    return eqs


def gauss_jordan(
    eqs: list[Equation],
    order: list[str]
) -> tuple[list[Equation], dict[str, int]]:
    """Reduce a sparse linear system to reduced row echelon form.

    Parameters
    ----------
    eqs : list of Equation
        The equations to reduce.
    order : list of str
        The order in which to choose pivot variables.

    Returns
    -------
    done : list of Equation
        The reduced pivot rows. Each has a coefficient of 1 on its pivot
        variable and 0 on every other pivot variable.
    pivots : dict of str to int
        Maps each pivot variable to its row index in `done`. Variables
        with no entry are free.

    Raises
    ------
    ValueError
        If the equations contradict each other.
    """
    rows = [(dict(c), r) for c, r in eqs]
    done = []
    pivots = {}

    for var in order:
        idx = next((i for i, (c, _) in enumerate(rows) if c.get(var)), None)
        if idx is None:
            # free variable
            continue

        c, r = rows.pop(idx)
        p = c[var]
        c = {k: v / p for k, v in c.items()}  # make the pivot 1
        r = r / p

        def eliminate(row: Equation) -> Equation:
            """
            Subtract a multiple of the pivot row to clear `var` from `row`.
            """
            rc, rr = row
            f = rc.get(var)
            if not f:
                return row

            new = dict(rc)
            for k, v in c.items():
                nv = new.get(k, 0) - f * v
                if nv:
                    new[k] = nv
                else:
                    # keep rows sparse
                    new.pop(k, None)

            return new, rr - f * r

        rows = [eliminate(x) for x in rows]
        done = [eliminate(x) for x in done]

        done.append((c, r))

        pivots[var] = len(done) - 1

    for c, r in rows:
        # leftover rows have the form 0 = r
        if not c and r != 0:
            raise ValueError("instructions contradict each other")

    return done, pivots


if __name__ == "__main__":
    print(f"Solution to part 1: {Solution.part_1()}")
    print(f"Solution to part 2: {Solution.part_2()}")
