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
PAIRS = {
        ('E', 'N'),
        ('E', 'S'),
        ('E', 'W'),
        ('N', 'S'),
        ('N', 'W'),
        ('S', 'W'),
        }


class NoPath(Exception):
    pass


class RecursiveRoom(Grid):
    name = ''

    def __init__(self, name):
        super().__init__()
        self.name = name

    def __str__(self):
        lines = []
        for y in range(self.height):
            lines.append(''.join(self.cells[y]))
        return '\n'.join(lines)

    def get_path_string(self, path):
        path_cells = {x[0] for x in path}
        lines = []
        for y in range(self.height):
            row = []
            for x in range(self.width):
                label = self.cells[y][x]
                if (x, y) in path_cells:
                    label = "[red]O[/]"
                row.append(label)
            lines.append(''.join(row))
        return '\n'.join(lines)


class MundaneRoom(SparseGrid):
    name = ''
    exits = None
    costs = None
    connections = None

    def __init__(self, name):
        super().__init__()
        self.name = name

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
        self.costs.update(self.get_all_costs())
        self.connections = set()
        for key, cost in self.costs.items():
            if cost is not None:
                self.connections |= set(key)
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

    def get_all_costs(self):
        result = {}
        for pair in PAIRS:
            cost = self.get_cost(*pair)
            if cost is not None:
                result[pair] = cost
        return result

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
        self.costs = {}
        self.size = None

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

            recursive = RecursiveRoom(name).parse(stream, stop_on_blank=True)
            mundane = MundaneRoom(name).parse(stream, stop_on_blank=True)

            # Discard one extra blank line
            stream.readline()

            self.rooms[name] = (recursive, mundane)
            if self.size is None:
                # Assuming that all rooms are squares of the same size
                self.size = recursive.width
        return self

    def get_room_name(self, coords):
        name = 'T'
        for pos in coords:
            name = self.rooms[name][0].get_value(pos)
        return name

    def get_room_path(self, start, name):
        """Get the shortest path to the eastern edge of a recursive room."""
        recursive, mundane = self.rooms[name]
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
            if x == end:
                steps = room.get_cost(entrance, 'E')
                if steps is not None:
                    result = [(p, dist[node] + steps)]
                    path = trace[node]
                    while path:
                        p, _ = path
                        result.append((p, dist[path]))
                        path = trace.get(path, None)
                    return list(reversed(result))

            for d, v in VECTORS.items():
                if d == entrance:
                    # No point immediately going back out the way we came in
                    continue
                target = tuple(map(add, p, v))
                if not recursive.in_bound(target):
                    continue

                new = (target, OPPOSITES[d])
                steps = room.get_cost(entrance, d)
                if steps is None:
                    # No possible path
                    continue

                target_room = recursive.get_value(target)
                target_entrance = OPPOSITES[d]
                target_connections = self.rooms[target_room][1].connections
                if target_entrance not in target_connections:
                    # This path would dead-end in the target room so don't
                    # bother checking it.
                    continue

                score = dist[node] + steps + 1
                if score < dist[new]:
                    dist[new] = score
                    trace[new] = node
                    dx = size * (end + 1 - target[0])
                    f = score + dx
                    q.set_priority(new, f)
            explored.add(node)
        return None

    def get_room_cost(self, start, name) -> int:
        """Get the minimum steps to the eastern edge of a recursive room."""
        path = self.get_room_path(start, name)
        position, steps = path[-1]
        return steps

    def get_path_cost(self, name, depth, start, end) -> int:
        key = (name, depth, frozenset({start, end}))
        if key in self.costs:
            return self.costs[key]

    def expand_room(self, name: str) -> RecursiveRoom:
        source = self.rooms[name][0]
        result = RecursiveRoom(name)
        size = source.width
        result.height = source.height * size
        result.width = source.width * size
        row = [None for _ in range(result.width)]
        result.cells = [list(row) for _ in range(result.height)]

        for y in range(source.height):
            for x in range(source.width):
                r = source.get_value((x, y))
                room = self.rooms[r][0]
                for iy in range(room.height):
                    for ix in range(room.width):
                        value = room.get_value((ix, iy))
                        result.cells[y * size + iy][x * size + ix] = value
        return result


def parse(stream) -> RoomSet:
    return RoomSet().parse(stream)


def run(stream, test: bool = False):
    with timing("Part 1"):
        rooms = parse(stream)
        result1 = 0

    with timing("Part 2"):
        result2 = 0

    return (result1, result2)
