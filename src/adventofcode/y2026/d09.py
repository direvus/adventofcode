"""Advent of Code 2026

Day 9: Peaceful Parlor

https://adventofcode.com/2026/day/9
"""
import logging  # noqa: F401
from operator import add, sub, neg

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
    total_traces = None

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

    def get_trace_options(self, position):
        """Return the possible traces for `position`."""
        neighbours = self.get_valid_neighbours(position)
        result = set()
        required = set()
        vectors = set()
        for n in neighbours:
            vector = tuple(map(sub, n, position))
            value = self.get_value(n)
            vectors.add(vector)
            if value in CONNECTIONS:
                required.add(vector)

        for trace, connects in CONNECTIONS.items():
            if not required.issubset(connects):
                continue
            if connects.issubset(vectors):
                result.add(trace)
        return result

    def get_first_trace(self):
        for p in self.iter_cells():
            value = self.get_value(p)
            if value in CONNECTIONS:
                return p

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
        return result

    def get_next_move(self, position, trace, move):
        reverse = tuple(map(neg, move))
        vectors = CONNECTIONS[trace] - {reverse}
        return tuple(vectors)[0]

    def find_next_unknown(self, start, position, move):
        trace = self.get_value(position)
        while trace != '.':
            move = self.get_next_move(position, trace, move)
            position = tuple(map(add, position, move))
            if position == start:
                return (None, None)
            trace = self.get_value(position)
        return position, move

    def get_total_traces(self):
        if self.total_traces is not None:
            return self.total_traces

        self.total_traces = 0
        for p in self.iter_cells():
            value = self.get_value(p)
            if value != '#':
                self.total_traces += 1
        return self.total_traces

    def is_complete(self, start):
        total = self.get_total_traces()

        count = 0
        position = start
        move = (0, 0)
        while True:
            trace = self.get_value(position)
            move = self.get_next_move(position, trace, move)
            position = tuple(map(add, position, move))
            count += 1
            if position == start:
                return count == total

    def find_path(self, start, position, move):
        """Find a route across the board."""
        position, move = self.find_next_unknown(start, position, move)
        if position is None:
            # We are back at the start
            return self.is_complete(start)
        options = self.get_trace_options(position)
        x, y = position
        for option in options:
            self.cells[y][x] = option
            modified = self.find_all_traces()
            if self.find_path(start, position, move):
                return True
            # OK, that didn't work out, revert all the modified cells.
            for mx, my in modified:
                self.cells[my][mx] = '.'
        # None of the options were viable, revert this cell too.
        self.cells[y][x] = '.'
        return False

    def find_full_path(self):
        start = self.get_first_trace()
        move = (0, 0)
        if not self.find_path(start, start, move):
            raise ValueError("No path found!")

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
        """Return the print time for all cells."""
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
        board.find_full_path()
        result2 = board.get_total_print_time()

    return (result1, result2)
