"""Advent of Code 2026 - Day 06 Parts 1 and 2."""
import re
from collections import defaultdict, deque
from pathlib import Path

TRANSFORMS = [
    lambda r, c: (r, c),
    lambda r, c: (-r, c),
    lambda r, c: (r, -c),
    lambda r, c: (-r, -c),
    lambda r, c: (c, r),
    lambda r, c: (-c, r),
    lambda r, c: (c, -r),
    lambda r, c: (-c, -r),
]


class Graph:
    """Undirected graph."""

    def __init__(self, instructions: list[str] | None = None) -> None:
        self._graph = defaultdict(set)

        if instructions:
            for x in instructions:
                self.add_instruction(x)

    @property
    def graph(self) -> defaultdict:
        """The internal adjacency dict."""
        return self._graph

    def add_instruction(self, instr: str) -> None:
        """Add an instruction to the graph."""
        nums = [int(n) for n in re.findall(r"\d+", instr)]

        root = nums[0]

        for node in nums[1:]:
            self.add(root, node)

    def add(self, node1: int | str, node2: int | str) -> None:
        """Add a pair of nodes to the graph."""
        self._graph[node1].add(node2)
        self._graph[node2].add(node1)

    def get_corners(self) -> list[int]:
        """Get corner nodes."""
        return [n for n, s in self._graph.items() if len(s) == 2]

    def bfs(self, start: int) -> int:
        """Find the distance of all nodes from `start`."""
        dist = {start: 0}
        queue = deque([start])

        while queue:
            node = queue.popleft()
            for nxt in self._graph[node]:
                if nxt not in dist:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)

        return dist

    def populate_grid(self, mid: int) -> dict[int, tuple[int]]:
        """Get the grid formed by the graph as a list of dicts."""

        def straight(u, v):
            """The light after v when moving from u to v in a straight line."""
            for w in self._graph[v]:
                if w != u and len(self._graph[w] & self._graph[u]) == 1:
                    return w

            return None  # v is on the edge of the grid

        def walk(u, v):
            """Every light past v, continuing in the direction u -> v."""
            while (w := straight(u, v)) is not None:
                yield w
                u, v = v, w

        def fill_row(node, east, r):
            pos[node] = (r, 0)
            pos[east] = (r, 1)

            for i, n in enumerate(walk(node, east), 2):
                pos[n] = (r, i)

            for i, n in enumerate(walk(east, node), 1):
                pos[n] = (r, -i)

        pos = {}
        E = next(iter(self._graph[mid]))
        W = straight(E, mid)
        N = next(n for n in self._graph[mid] if n not in (E, W))

        fill_row(mid, E, 0)
        for cur, step in ((N, -1), (straight(N, mid), 1)):
            prev, prev_e, r = mid, E, step
            while cur is not None:
                # east neighbor in this row
                [e] = (self._graph[cur] & self._graph[prev_e]) - {prev}
                fill_row(cur, e, r)

                nxt = straight(prev, cur)
                prev = cur
                prev_e = e
                cur = nxt
                r += step

        return pos

    def get_grid(self, mid: int) -> list[list[int]]:
        """Return the grid formed by the graph."""
        pos = self.populate_grid(mid)

        k = max(abs(r) for r, _ in pos.values())
        grid = [[None] * (2 * k + 1) for _ in range(2 * k + 1)]
        for light, (r, c) in pos.items():
            grid[r + k][c + k] = light

        return grid


class Solution:
    """Advent of Code 2026 - Day 06: Obscured Airfield."""

    @classmethod
    def read_input(cls) -> list[str]:
        """Read puzzle input and return as a list of strings.

        Returns
        -------
        list[str]
        """
        f_path = Path(__file__).parent / "input" / "input_06.txt"
        return Path(f_path).read_text(encoding="utf-8").splitlines()

    @classmethod
    def part_1(cls, inp: list[str]) -> int:
        """Solution to Part 1.

        Find the center node of the graph.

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
        1. Construct the undirected graph.
        2. Since the graph forms a square grid, find corner nodes
           (nodes with exactly 2 neighbors).
        3. On a grid, the number of steps between two lights is the row
           difference plus the column difference, so the middle light is the
           same number of steps from all four corners.
        3. Run BFS on all corners, then find the node that is equidistant
           from all 4 corners.
        """
        graph = Graph(inp)
        dists = [graph.bfs(c) for c in graph.get_corners()]

        return min(graph.graph, key=lambda n: max(d[n] for d in dists))

    @classmethod
    def part_2(cls, inp: list[str]) -> int:
        """Solution to Part 2.

        Find the coordinates of the target node.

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
        The coordinates in the example indicate we need to rotate the
        grid 90 degrees counter-clockwise.
        """
        target = 2026
        anchors = {
            1: (47, 30),
            2: (29, 59),
            3: (56, 35),
        }

        graph = Graph(inp)
        grid = graph.populate_grid(Solution.part_1(inp))

        # Try every transformation and check against known anchor points
        first, (ax, ay) = next(iter(anchors.items()))

        for t in TRANSFORMS:
            tx, ty = t(*grid[first])
            dx = ax - tx
            dy = ay - ty

            if all(
                t(*grid[i]) == (x - dx, y - dy)
                for i, (x, y) in anchors.items()
            ):
                x, y = t(*grid[target])

                return x + dx, y + dy

        raise ValueError("no orientation matches the anchors")


if __name__ == "__main__":
    puzzle_input = Solution.read_input()

    print(f"Solution to part 1: {Solution.part_1(puzzle_input)}")
    print(f"Solution to part 2: {Solution.part_2(puzzle_input)}")
