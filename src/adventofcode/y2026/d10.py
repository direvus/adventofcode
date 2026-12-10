"""Advent of Code 2026

Day 10: Icy Expanse

https://adventofcode.com/2026/day/10
"""
import functools  # noqa: F401
import logging  # noqa: F401
from operator import mul

from adventofcode.grid import SparseGrid
from adventofcode.util import (
        INF, get_manhattan_distance, infinidict, timing, PriorityQueue)


LEFT = (-1, 0)
RIGHT = (1, 0)
UP = (0, -1)
DOWN = (0, 1)

ROBOT = '[red]@[/]'
SHELTER = '[green]S[/]'


class NoPath(Exception):
    pass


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

    def get_neighbours(self, position):
        return (self.get_adjacent(position) - self.cells) - set(self.robots)

    def find_path(self, start, goal):
        trace = {}
        q = PriorityQueue()
        q.push(start, get_manhattan_distance(start, goal))
        dist = infinidict()
        dist[start] = 0
        explored = set()

        while q:
            cost, node = q.pop()
            if node == goal:
                return cost

            for n in self.get_neighbours(node):
                score = dist[node] + 1
                if score < dist[n]:
                    dist[n] = score
                    trace[n] = node
                    f = score + get_manhattan_distance(n, goal)
                    q.set_priority(n, f)
            explored.add(node)
        raise NoPath(f"No path found from {start} to {goal}")

    def get_instruction_count(self):
        result = 0
        shelters = set(self.shelters)
        for i, robot in enumerate(self.robots):  # accidental Asimov joke
            best = INF
            target = None
            for s in shelters:
                try:
                    cost = self.find_path(robot, s)
                    if cost < best:
                        best = cost
                        target = s
                except NoPath:
                    pass
            if target is None:
                raise ValueError(f"No path to any shelter for robot #{i + 1}")
            self.robots[i] = target
            shelters.remove(target)
            result += best
        return result

    def __str__(self):
        lines = []
        for y in range(self.height):
            cells = []
            for x in range(self.width):
                p = x, y
                if p in self.cells:
                    char = '#'
                elif p in self.robots:
                    char = ROBOT
                elif p in self.shelters:
                    char = SHELTER
                else:
                    char = '·'
                cells.append(char)
            lines.append(''.join(cells))
        return '\n'.join(lines)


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
