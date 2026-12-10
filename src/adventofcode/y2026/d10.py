"""Advent of Code 2026

Day 10: Icy Expanse

https://adventofcode.com/2026/day/10
"""
import functools  # noqa: F401
import logging  # noqa: F401
from operator import add, mul

from adventofcode.grid import SparseGrid
from adventofcode.util import (
        INF, get_manhattan_distance, infinidict, move, timing, PriorityQueue)


LEFT = (-1, 0)
RIGHT = (1, 0)
UP = (0, -1)
DOWN = (0, 1)

VECTORS = {
        'L': LEFT,
        'R': RIGHT,
        'U': UP,
        'D': DOWN,
        }

ROBOT = '[red]@[/]'
SHELTER = '[green]S[/]'


class NoPath(Exception):
    pass


class Region(SparseGrid):
    def __init__(self):
        super().__init__()
        self.shelters = set()
        self.robots = []
        self.targets = []

    def parse_cell(self, position: type, value: str):
        if value == '#':
            self.cells.add(position)
        elif value == '@':
            self.robots.append(position)
        elif value == 'S':
            self.shelters.add(position)

    def get_neighbours(self, position):
        return (self.get_adjacent(position) - self.cells) - set(self.robots)

    def get_moves(self, positions):
        neighbours = [self.get_neighbours(x) for x in positions]
        result = []
        for v in VECTORS.values():
            moved = False
            dests = []
            for i, pos in enumerate(positions):
                dest = tuple(map(add, pos, v))
                if dest in neighbours[i]:
                    moved = True
                else:
                    dest = pos
                dests.append(dest)
            if moved:
                result.append(tuple(dests))
        return result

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
        self.targets = []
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
                self.targets.append(None)
                raise ValueError(f"No path to any shelter for robot #{i + 1}")
            shelters.remove(target)
            self.targets.append(target)
            result += best
        return result

    def get_broadcast_instruction_count(self):
        trace = {}
        q = PriorityQueue()
        start = tuple(self.robots)
        goal = tuple(self.targets)
        q.push(start, get_max_distance(start, goal))
        dist = infinidict()
        dist[start] = 0
        explored = set()

        while q:
            cost, node = q.pop()
            self.robots = list(node)
            if node == goal:
                return cost

            for n in self.get_moves(node):
                score = dist[node] + 1
                if score < dist[n]:
                    dist[n] = score
                    trace[n] = node
                    f = score + get_max_distance(n, goal)
                    q.set_priority(n, f)
            explored.add(node)
        raise NoPath(f"No path found from {start} to {goal}")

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


def get_max_distance(points1, points2):
    return max(map(get_manhattan_distance, points1, points2))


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
        counts = [r.get_broadcast_instruction_count() for r in regions]
        result2 = functools.reduce(mul, counts)

    return (result1, result2)
