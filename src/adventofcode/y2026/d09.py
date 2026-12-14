"""Advent of Code 2026

Day 9: Peaceful Parlor

https://adventofcode.com/2026/day/9
"""
import logging  # noqa: F401
from operator import add, sub

from adventofcode.grid import Grid
from adventofcode.util import timing


LEFT = (-1, 0)
RIGHT = (1, 0)
UP = (0, -1)
DOWN = (0, 1)

CONNECTIONS = {
        '-': {LEFT, RIGHT},
        '|': {UP, DOWN},
        'F': {RIGHT, DOWN},
        '7': {LEFT, DOWN},
        'L': {RIGHT, UP},
        'J': {LEFT, UP},
        }
MOVES = {
        '-': {RIGHT: RIGHT, LEFT: LEFT},
        '|': {UP: UP, DOWN: DOWN},
        'F': {LEFT: DOWN, UP: RIGHT},
        '7': {RIGHT: DOWN, UP: LEFT},
        'L': {LEFT: UP, DOWN: RIGHT},
        'J': {RIGHT: UP, DOWN: LEFT},
        }
COSTS = {
        '-': 3,
        '|': 2,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
        }
EXCLUSIONS = {
        'F': {
            ((1, 1), 'J'),
            },
        '7': {
            ((-1, 1), 'L'),
            },
        'L': {
            ((1, -1), '7'),
            },
        'J': {
            ((-1, -1), 'F'),
            },
        }
DRAWING = {
        '#': '░',
        '.': '·',
        '-': '─',
        '|': '│',
        'F': '╭',
        '7': '╮',
        'L': '╰',
        'J': '╯',
        }


class InvalidBoard(ValueError):
    pass


class Board(Grid):
    unknown_count = 0
    trace_count = 0
    loop_detection_limit = 0

    def parse_cell(self, position: tuple, value: str | int):
        if value == '.':
            self.unknown_count += 1
        if value != '#':
            self.trace_count += 1
        return value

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

    def set_trace(self, position, value):
        old = self.cells[position[1]][position[0]]
        self.cells[position[1]][position[0]] = value
        if value == '.' and old != '.':
            self.unknown_count += 1
        elif value != '.' and old == '.':
            # Assumes we won't use set_trace with '#'
            self.unknown_count -= 1
        return value

    def find_trace(self, position):
        """Return the trace type for `position`, if it can be determined."""
        neighbours = self.get_valid_neighbours(position)
        if len(neighbours) != 2:
            return None

        vectors = {tuple(map(sub, x, position)) for x in neighbours}
        for trace, connects in CONNECTIONS.items():
            if vectors == connects:
                return trace

    def has_exclusion(self, position, trace):
        """Return whether `trace` at `position` would be excluded.

        Exclusions check for situations like:

        .7
        L.

        This would inevitably lead to a small closed loop that will be
        expensive to detect later on.
        """
        for v, x in EXCLUSIONS.get(trace, []):
            p = tuple(map(add, position, v))
            if self.get_value(p) == x:
                return True
        return False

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
            if not connects.issubset(vectors):
                continue
            if not self.has_exclusion(position, trace):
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
                self.set_trace(p, trace)
                result.add(p)
        return result

    def find_all_traces(self):
        """Populate all trace types that can be decided immediately.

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

    def get_next_move(self, trace, move=None):
        if move is None:
            return tuple(MOVES[trace].values())[0]
        return MOVES[trace][move]

    def find_next_unknown(self, start, position, move):
        trace = self.get_value(position)
        while trace != '.':
            move = self.get_next_move(trace, move)
            position = tuple(map(add, position, move))
            if position == start:
                return (None, None)
            trace = self.get_value(position)
        return position, move

    def has_loop(self, start, trace):
        """Detect loops in paths.

        Walk along the path from `start`, supposing that `start` has `trace`.
        If a loop is detected within `limit` steps, return True. If the path
        encounters an unknown cell, or exceeds `limit` steps without returning
        to `start`, return False.
        """
        position = start
        move = None
        count = 0
        while trace != '.' and count < self.loop_detection_limit:
            move = self.get_next_move(trace, move)
            position = tuple(map(add, position, move))
            count += 1
            if position == start:
                return True
            trace = self.get_value(position)
        return False

    def is_complete(self, start):
        if self.unknown_count > 0:
            return False

        position = start
        move = None
        count = 0
        while True:
            trace = self.get_value(position)
            move = self.get_next_move(trace, move)
            position = tuple(map(add, position, move))
            count += 1
            if position == start:
                return count == self.trace_count

    def find_adjacent_traces(self, position):
        q = [position]
        modified = set()
        while q:
            p = q.pop()
            for n in self.get_adjacent(p):
                trace = self.get_value(n)
                if trace != '.':
                    if trace != '#' and self.has_loop(n, trace):
                        return modified, False
                    continue
                options = self.get_trace_options(n)
                num_options = len(options)
                if num_options == 0:
                    return modified, False
                elif num_options == 1:
                    trace = tuple(options)[0]
                    if self.has_exclusion(n, trace) or self.has_loop(n, trace):
                        return modified, False
                    self.set_trace(n, trace)
                    modified.add(n)
                    q.append(n)
        return modified, True

    def find_path(self, start, position, move):
        """Find a route across the board."""
        position, move = self.find_next_unknown(start, position, move)
        if position is None:
            # We are back at the start
            return self.is_complete(start)
        options = self.get_trace_options(position)

        for option in options:
            self.set_trace(position, option)
            modified, valid = self.find_adjacent_traces(position)

            if valid and self.find_path(start, position, move):
                return True
            else:
                # OK, that option didn't work out, revert all the modified
                # cells.
                for m in modified:
                    self.set_trace(m, '.')
        # None of the options were viable, revert this cell and signal failure
        # back to the caller.
        self.set_trace(position, '.')
        return False

    def solve_region(self, position):
        """Try to solve a region.

        Work by eliminating choices that would lead to a small disconnected
        loop, and if that leaves only one viable option, lock it in. If the
        region cannot be solved by this method, leave it as-is.
        """
        options = self.get_trace_options(position)
        successful = []
        if len(options) == 1:
            successful = list(options)
        else:
            for option in options:
                self.set_trace(position, option)
                modified, valid = self.find_adjacent_traces(position)

                if valid and self.has_loop(position, option):
                    valid = False

                if valid:
                    successful.append(option)

                # Revert the modified cells back to unknown for now
                for m in modified:
                    self.set_trace(m, '.')

        if len(successful) == 1:
            self.set_trace(position, successful[0])
            return True
        else:
            self.set_trace(position, '.')
            return False

    def find_unknown_regions(self):
        """Locate contiguous regions of unknown cells.

        Return the regions as a list of sets of positions.
        """
        result = []
        cells = set()
        for p in self.iter_cells():
            trace = self.get_value(p)
            if trace == '.':
                cells.add(p)

        while cells:
            cell = cells.pop()
            queue = {cell}
            group = {cell}
            while queue:
                cell = queue.pop()
                for p in self.get_adjacent(cell):
                    if p in cells:
                        group.add(p)
                        queue.add(p)
                        cells.remove(p)

            result.append(group)
        return result

    def solve_unknown_regions(self):
        regions = self.find_unknown_regions()
        regions.sort(key=lambda x: len(x))

        for region in regions:
            while region:
                cell = region.pop()
                if self.get_value(cell) == '.':
                    self.solve_region(cell)
        self.find_all_traces()

    def solve_unknown_regions_progressive(self):
        min_limit = 20
        max_limit = self.trace_count - 1
        for limit in range(min_limit, max_limit, 20):
            self.loop_detection_limit = limit
            self.solve_unknown_regions()

    def find_full_path(self):
        start = self.get_first_trace()
        move = None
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
            lines.append(''.join([DRAWING[c] for c in self.cells[y]]))
        return '\n'.join(lines)

    def get_region_string(self, cell, radius):
        lines = []
        x, y = cell
        miny = max(0, y - radius)
        maxy = min(self.height - 1, y + radius)
        minx = max(0, x - radius)
        maxx = min(self.width - 1, x + radius)
        for y in range(miny, maxy + 1):
            row = self.cells[y][minx:maxx + 1]
            indent = ' -> ' if y == cell[1] else '    '
            lines.append(indent + ''.join([DRAWING[c] for c in row]))
        lines.append(' ' * (4 + x - minx) + '^')
        return '\n'.join(lines)


def parse(stream) -> str:
    return Board().parse(stream)


def run(stream, test: bool = False):
    with timing("Part 1"):
        board = parse(stream)
        board.find_all_traces()
        result1 = board.get_total_print_time()

    with timing("Part 2"):
        board.solve_unknown_regions_progressive()
        board.find_full_path()
        result2 = board.get_total_print_time()

    return (result1, result2)
