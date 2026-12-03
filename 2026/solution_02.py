"""Advent of Code 2026 - Day 02 Parts 1 and 2."""
from collections import Counter
from pathlib import Path

COLORS = "roygbv"
COLOR_IDX = {c: i for i, c in enumerate(COLORS)}


class Solution:
    """Advent of Code 2026 - Day 02: Fulminating Farmland."""

    @classmethod
    def read_input(cls) -> str:
        """Read puzzle input.

        Returns
        -------
        str
        """
        f_path = Path(__file__).parent / "input" / "input_02.txt"
        return Path(f_path).read_text(encoding="utf-8").strip()

    @classmethod
    def part_1(cls, program: str) -> int:
        """Solution to Part 1.

        Find the total distance the robot moves given a prescribed program of
        waypoints.

        Parameters
        ----------
        program: str
            Puzzle input.

        Returns
        -------
        int
            Puzzle solution.

        Breakdown
        ---------
        We need to find the total distance moving along the path. To do this,
        we first break up the path into waypoint pairs. Then we simply compute
        the cumulative distance between all waypoint pairs.

        The fact that the waypoints "appear in a repeating pattern" is a big
        hint that we can shortcut a more traditional distance calculation and
        do a cyclical calculation.
        """
        # Append "r" to first waypoint list since we always start on red
        return sum(
            cls.get_distance(a, b) for a, b in zip("r" + program, program))

    @classmethod
    def part_2(cls, program: str) -> int:
        """Solution to Part 2.

        Rearrange the prescribed waypoint program to yield the longest travel
        distance.

        Parameters
        ----------
        program: str
            Puzzle input.

        Returns
        -------
        int
            Puzzle solution.

        Breakdown
        ---------
        We are tasked with rearranging the program to yield the longest travel
        distance for the robot. We don't actually need to produce a re-arranged
        program string, we just need to compute the longest possible distance.

        The waypoint pairs that yield the longest distance is waypoints of
        the same color (n and n), followed by a color and the color that
        precedes it in the `COLORS` string (n and n - 1), then (n and n - 2),
        and so on.

        First, we count of how many of each color are present in the program.
        Then, for each color `c` in the program, we iterate over all other
        colors (`c_n`) in order of maximum distance from `c`. If that color is
        still available, add `distance(c, c_n)` to the total distance and
        decrement its count to mark it as used.

        With this algorithm, each color `c` only requires 6 checks in the
        worst case.
        """
        # Start on red with value 0
        curr_val = 0
        total_dist = 0

        choices = Counter(program)

        for _ in program:
            for back_val in range(6):
                c = COLORS[(curr_val - back_val) % 6]

                if choices[c]:
                    choices[c] -= 1
                    total_dist += 6 - back_val
                    curr_val = COLORS.index(c)
                    break

        return total_dist

    @classmethod
    def get_distance(cls, curr: str, nxt: str) -> int:
        """Get the distance from `curr` waypoint to `nxt`.

        This computes the forward steps from `curr` to `nxt` around the cycle
        (1-6; same color = 6).

        Parameters
        ----------
        curr : str
            Current waypoint.
        nxt : str
            Next waypoint.

        Returns
        -------
        int
            Distance from `curr` to `nxt`.
        """
        return (COLOR_IDX[nxt] - COLOR_IDX[curr] - 1) % 6 + 1


if __name__ == "__main__":
    puzzle_input = Solution.read_input()

    print(f"Solution to part 1: {Solution.part_1(puzzle_input)}")
    print(f"Solution to part 2: {Solution.part_2(puzzle_input)}")
