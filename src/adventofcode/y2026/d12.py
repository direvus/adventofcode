"""Advent of Code 2026

Day 12: Unfathomable Workshop

https://adventofcode.com/2026/day/12
"""
import logging  # noqa: F401
import re

from adventofcode.grid import Grid, SparseGrid
from adventofcode.util import (
        get_manhattan_distance, infinidict, timing, PriorityQueue)


VECTORS = {
        'N': (0, -1),
        'E': (1, 0),
        'S': (0, 1),
        'W': (-1, 0),
        }


class NoPath(Exception):
    pass


class RecursiveRoom(Grid):
    def __str__(self):
        lines = []
        for y in range(self.height):
            lines.append(''.join(self.cells[y]))
        return '\n'.join(lines)


class MundaneRoom(SparseGrid):
    exits = None
    costs = None

    def parse(self, stream, **kwargs):
        super().parse(stream, **kwargs)

        mid = self.width // 2
        end = self.width - 1
        self.exits = {
                'N': (mid, 0),
                'E': (end, mid),
                'S': (mid, end),
                'W': (0, mid)}

        self.costs = {}
        return self

    def __str__(self):
        lines = []
        for y in range(self.height):
            chars = []
            for x in range(self.width):
                chars.append('#' if (x, y) in self.cells else '.')
            lines.append(''.join(chars))
        return '\n'.join(lines)

    def get_exit(self, direction: str):
        return self.exits[direction]

    def get_neighbours(self, position):
        return self.get_adjacent(position) - self.cells

    def get_cost(self, from_exit: str, to_exit: str):
        key = (from_exit, to_exit)
        if key in self.costs:
            return self.costs[key]

        start = self.get_exit(from_exit)
        end = self.get_exit(to_exit)

        trace = {}
        q = PriorityQueue()
        q.push(start, get_manhattan_distance(start, end))
        dist = infinidict()
        dist[start] = 0
        explored = set()

        while q:
            cost, node = q.pop()
            if node == end:
                self.costs[key] = cost
                return cost

            for n in self.get_neighbours(node):
                score = dist[node] + 1
                if score < dist[n]:
                    dist[n] = score
                    trace[n] = node
                    f = score + get_manhattan_distance(n, end)
                    q.set_priority(n, f)
            explored.add(node)
        raise NoPath(f"No path found from {start} to {end}")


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
    return rooms


def run(stream, test: bool = False):
    with timing("Part 1"):
        rooms = parse(stream)

        logging.debug(rooms['T'][1].get_cost('W', 'E'))
        result1 = 0

    with timing("Part 2"):
        result2 = 0

    return (result1, result2)
