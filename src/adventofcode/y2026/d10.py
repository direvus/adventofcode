"""Advent of Code 2026

Day 10: Icy Expanse

https://adventofcode.com/2026/day/10
"""
import functools  # noqa: F401
import logging  # noqa: F401
from operator import mul

from adventofcode.grid import SparseGrid
from adventofcode.util import timing


class Region(SparseGrid):
    def __init__(self):
        super().__init__()
        self.shelters = set()
        self.robots = []

    def parse_cell(self, position: type, value: str):
        if value == '#':
            self.cells.add(position)
        elif value == '@':
            self.robots.append(position)
        elif value == 'S':
            self.shelters.add(position)

    def get_instruction_count(self):
        return 0


def parse(stream) -> list[Region]:
    result = []
    lines = []
    for line in stream:
        line = line.strip()
        if line:
            lines.append(line)
        else:
            if lines:
                region = Region().parse(lines)
                result.append(region)
                lines = []
            continue
    if lines:
        region = Region().parse(lines)
        result.append(region)

    return result


def run(stream, test: bool = False):
    with timing("Part 1"):
        regions = parse(stream)
        counts = [r.get_instruction_count() for r in regions]
        result1 = functools.reduce(mul, counts)

    with timing("Part 2"):
        result2 = 0

    return (result1, result2)
