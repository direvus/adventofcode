"""Advent of Code 2026

Day 12: Unfathomable Workshop

https://adventofcode.com/2026/day/12
"""
import logging  # noqa: F401
import re
from operator import add

from adventofcode.grid import Grid, SparseGrid
from adventofcode.util import (
        get_manhattan_distance, infinidict, timing, PriorityQueue)


VECTORS = {
        'N': (0, -1),
        'E': (1, 0),
        'S': (0, 1),
        'W': (-1, 0),
        }
OPPOSITES = {
        'N': 'S',
        'E': 'W',
        'S': 'N',
        'W': 'E',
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
        key = tuple(sorted((from_exit, to_exit)))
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
        self.costs[key] = None
        return None

    def get_exit_costs(self, from_exit: str):
        result = {}
        for d in VECTORS.keys():
            if d == from_exit:
                continue
            cost = self.get_cost(from_exit, d)
            if cost is not None:
                result[d] = cost
        return result


class RoomSet:
    def __init__(self):
        self.rooms = {}

    def parse(self, stream):
        titles = re.compile(r'^Room "(\w)":')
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

            self.rooms[name] = (recursive, mundane)
        return self

    def get_cost(self, start):
        recursive, mundane = self.rooms['T']
        size = recursive.width
        trace = {}
        q = PriorityQueue()
        node = (start, 'W')
        q.push(node, size ** 2 - 1)
        dist = infinidict()
        dist[node] = 0
        explored = set()
        end = size - 1

        while q:
            priority, node = q.pop()
            p, entrance = node
            x, y = p
            room_name = recursive.get_value(p)
            room = self.rooms[room_name][1]
            logging.debug(
                    f"In room `{room_name}` at {p} {entrance}")
            if x == end:
                steps = room.get_cost(entrance, 'E')
                if steps is not None:
                    return dist[node] + steps

            for d, v in VECTORS.items():
                if d == entrance:
                    # No point immediately going back out the way we came in
                    continue
                target = tuple(map(add, p, v))
                if not recursive.in_bound(target):
                    continue

                logging.debug(f"Consider moving {d} -> {target} ...")
                new = (target, OPPOSITES[d])
                steps = room.get_cost(entrance, d)
                if steps is None:
                    # No possible path
                    logging.debug("No path")
                    continue

                score = dist[node] + steps + 1
                logging.debug(f"{steps} steps for a total score of {score}")
                if score < dist[new]:
                    dist[new] = score
                    trace[new] = node
                    dx = size * (end + 1 - target[0])
                    f = score + dx
                    q.set_priority(new, f)
            explored.add(node)
        return None


def parse(stream) -> RoomSet:
    return RoomSet().parse(stream)


def run(stream, test: bool = False):
    with timing("Part 1"):
        rooms = parse(stream)
        start = (0, 2)
        cost = rooms.get_cost(start)
        logging.debug(f"Cost from {start} = {cost}")
        result1 = 0

    with timing("Part 2"):
        result2 = 0

    return (result1, result2)
