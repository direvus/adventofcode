"""Advent of Code 2026

Day 3: Foggy Forest

https://adventofcode.com/2026/day/3
"""
import logging  # noqa: F401

from itertools import combinations

from adventofcode.util import timing
from adventofcode.grid import SparseGrid


class TreeGrid(SparseGrid):
    def has_square(self, start, size):
        x1, y1 = start
        x2 = x1 + size - 1
        y2 = y1 + size - 1

        logging.debug(f"{start} for {size}")
        return (
                (x1, y2) in self.cells and
                (x2, y1) in self.cells and
                (x2, y2) in self.cells)

    def count_squares(self, start):
        x, y = start
        limit = min(self.width - x, self.height - y)
        return sum(int(self.has_square(start, n)) for n in range(2, limit + 1))

    def count_all_squares(self):
        return sum(self.count_squares(x) for x in self.cells)


class RotatableTreeGrid(TreeGrid):
    def copy(self, other):
        self.cells = set(other.cells)
        self.width = other.width
        self.height = other.height

    def has_square(self, a, b):
        ax, ay = a
        bx, by = b
        if ay >= by:
            return False
        dx = bx - ax
        dy = by - ay

        return (
                (bx - dy, by + dx) in self.cells and
                (ax - dy, ay + dx) in self.cells)

    def count_all_squares(self):
        result = 0
        for com in combinations(self.cells, 2):
            a, b = sorted(com)
            if self.has_square(a, b):
                result += 1
        return result


def run(stream, test: bool = False):
    with timing("Part 1"):
        grid = TreeGrid().parse(stream)
        result1 = grid.count_all_squares()

    with timing("Part 2"):
        grid2 = RotatableTreeGrid()
        grid2.copy(grid)
        result2 = grid2.count_all_squares()

    return (result1, result2)
