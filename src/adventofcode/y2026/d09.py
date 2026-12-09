"""Advent of Code 2026

Day 9: Peaceful Parlor

https://adventofcode.com/2026/day/9
"""
import logging  # noqa: F401
from operator import add, sub

from adventofcode.grid import Grid
from adventofcode.util import timing


CONNECTIONS = {
        '-': {(-1, 0), (1, 0)},
        '|': {(0, -1), (0, 1)},
        'F': {(1, 0), (0, 1)},
        '7': {(-1, 0), (0, 1)},
        'L': {(1, 0), (0, -1)},
        'J': {(-1, 0), (0, -1)},
        }
COSTS = {
        '-': 3,
        '|': 2,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
        }


class Board(Grid):
    def get_valid_neighbours(self, position):
        neighbours = self.get_adjacent(position)
        unknown = set()
        known = set()
        for n in neighbours:
            value = self.get_value(n)
            if value == '#':
                continue
            elif value == '.':
                unknown.add(n)
                continue

            connects = {tuple(map(add, n, v)) for v in CONNECTIONS[value]}
            if position in connects:
                known.add(n)
        if len(known) == 2:
            return known
        return unknown | known

    def find_trace(self, position):
        """Return the trace type for `position`, if it can be determined."""
        neighbours = self.get_valid_neighbours(position)
        if len(neighbours) != 2:
            return None

        vectors = {tuple(map(sub, x, position)) for x in neighbours}
        for trace, connects in CONNECTIONS.items():
            if vectors == connects:
                return trace

    def find_traces(self):
        """Populate trace types for damaged cells.

        Perform a single pass over the board and populate all the trace types
        that can be determined.

        Return the set of positions where traces were found in this pass.
        """
        result = set()
        for p in self.iter_cells():
            value = self.get_value(p)
            if value != '.':
                continue

            trace = self.find_trace(p)
            if trace is not None:
                x, y = p
                self.cells[y][x] = trace
                result.add(p)
        return result

    def find_all_traces(self):
        """Populate all trace types that can be found.

        Continue iterating over the board and identifying unknown traces until
        a pass completes with no new traces identified.
        """
        result = set()
        while True:
            found = self.find_traces()
            if len(found) == 0:
                return result
            result |= found

    def get_print_time(self, position):
        """Return the print time for the given cell.

        If the trace is not known, return zero. Otherwise, return the base time
        for the trace type multiplied by the position factor for the cell.
        """
        base = COSTS.get(self.get_value(position), 0)
        if base == 0:
            return 0

        x, y = position
        factor = x * 1000 + y + 1
        return base * factor

    def get_total_print_time(self):
        return sum(self.get_print_time(p) for p in self.iter_cells())

    def __str__(self):
        lines = []
        for y in range(self.height):
            lines.append(''.join(self.cells[y]))
        return '\n'.join(lines)


def parse(stream) -> str:
    return Board().parse(stream)


def run(stream, test: bool = False):
    with timing("Part 1"):
        board = parse(stream)
        board.find_all_traces()
        result1 = board.get_total_print_time()

    with timing("Part 2"):
        result2 = 0

    return (result1, result2)
