"""Advent of Code 2026

Day 12: Unfathomable Workshop

https://adventofcode.com/2026/day/12
"""
import logging  # noqa: F401
import re

from adventofcode.grid import Grid, SparseGrid
from adventofcode.util import timing


class RecursiveRoom(Grid):
    def __str__(self):
        lines = []
        for y in range(self.height):
            lines.append(''.join(self.cells[y]))
        return '\n'.join(lines)


class MundaneRoom(SparseGrid):
    def __str__(self):
        lines = []
        for y in range(self.height):
            chars = []
            for x in range(self.width):
                chars.append('#' if (x, y) in self.cells else '.')
            lines.append(''.join(chars))
        return '\n'.join(lines)


def parse(stream) -> str:
    titles = re.compile(r'^Room "(\w)":')
    rooms = {}
    while True:
        line = stream.readline().strip()
        if not line:
            break

        m = titles.search(line)
        assert m is not None
        name = m.group(1)

        # Discard one blank line
        stream.readline()

        recursive = RecursiveRoom().parse(stream, stop_on_blank=True)
        mundane = MundaneRoom().parse(stream, stop_on_blank=True)

        # Discard one extra blank line
        stream.readline()

        rooms[name] = (recursive, mundane)
    logging.debug(rooms)
    return rooms


def run(stream, test: bool = False):
    with timing("Part 1"):
        parsed = parse(stream)
        result1 = 0

    with timing("Part 2"):
        result2 = 0

    return (result1, result2)
