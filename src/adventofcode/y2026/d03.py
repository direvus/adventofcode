"""Advent of Code 2026

Day 3: Foggy Forest

https://adventofcode.com/2026/day/3
"""
import logging  # noqa: F401

from adventofcode.util import timing
from adventofcode.grid import SparseGrid


class TreeGrid(SparseGrid):
    def has_square(self, start, size):
        x1, y1 = start
        x2 = x1 + size - 1
        y2 = y1 + size - 1
    
        logging.debug(f"{start} for {size}")
        return ((x1, y2) in self.cells and (x2, y1) in self.cells and (x2, y2) in self.cells)

    def count_squares(self, start):
        x, y = start
        limit = min(self.width - x, self.height - y)
        logging.debug(tuple(int(self.has_square(start, n)) for n in range(2, limit + 1)))
        return sum(int(self.has_square(start, n)) for n in range(2, limit + 1))

    def count_all_squares(self):
        return(sum(self.count_squares(x) for x in self.cells))

def run(stream, test: bool = False):
    with timing("Part 1"):
        grid = TreeGrid().parse(stream)
        result1 = grid.count_all_squares()

    with timing("Part 2"):
        result2 = 0

    return (result1, result2)
