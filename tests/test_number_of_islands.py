import itertools
import unittest

from solutions.graphs.p0200_number_of_islands import Solution


def reference_count(grid):
    """Independent union-find oracle using only left and upper neighbors."""
    parent = {}

    def root(cell):
        while parent[cell] != cell:
            cell = parent[cell]
        return cell

    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            if value != "1":
                continue
            cell = (r, c)
            parent[cell] = cell
            for neighbor in ((r - 1, c), (r, c - 1)):
                if neighbor in parent:
                    parent[root(cell)] = root(neighbor)

    return len({root(cell) for cell in parent})


class TestNumberOfIslands(unittest.TestCase):
    def check_grid(self, grid, expected):
        snapshot = [row[:] for row in grid]
        self.assertEqual(Solution().numIslands(grid), expected)
        self.assertEqual(grid, snapshot)

    def test_single_cell_and_thin_grids(self):
        for rows, expected in (
            (["0"], 0),
            (["1"], 1),
            (["1011010"], 3),
            (["1", "1", "0", "1"], 2),
        ):
            with self.subTest(rows=rows):
                self.check_grid([list(row) for row in rows], expected)

    def test_diagonal_and_ring(self):
        self.check_grid([list(row) for row in ("101", "010", "101")], 5)
        self.check_grid([list(row) for row in ("111", "101", "111")], 1)

    def test_all_small_rectangular_grids(self):
        for rows, cols in ((1, 3), (2, 3), (3, 3), (3, 4)):
            for values in itertools.product("01", repeat=rows * cols):
                grid = [
                    list(values[r * cols:(r + 1) * cols]) for r in range(rows)
                ]
                with self.subTest(rows=rows, cols=cols, values=values):
                    self.check_grid(grid, reference_count(grid))

    def test_maximum_dimensions(self):
        size = 300
        self.check_grid([["0"] * size for _ in range(size)], 0)
        self.check_grid([["1"] * size for _ in range(size)], 1)
        checkerboard = [
            ["1" if (r + c) % 2 == 0 else "0" for c in range(size)]
            for r in range(size)
        ]
        self.check_grid(checkerboard, size * size // 2)


if __name__ == "__main__":
    unittest.main()
