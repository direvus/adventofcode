"""Advent of Code 2026

Day 6: Obscured Airfield

https://adventofcode.com/2026/day/6
"""
import logging  # noqa: F401
import math
from collections import defaultdict

from adventofcode.util import timing
from adventofcode.grid import get_distance


class Graph:
    def __init__(self):
        self.edges = defaultdict(set)
        self.edge_counts = defaultdict(lambda: 0)
        self.size = 0

    def parse(self, stream):
        for line in stream:
            src, targets = line.strip().split('-')
            src = int(src)
            targets = {int(x) for x in targets.split(',')}

            self.edges[src].update(targets)
            self.edge_counts[src] += len(targets)
            for target in targets:
                self.edges[target].add(src)
                self.edge_counts[target] += 1
        self.size = int(math.sqrt(len(self.edges)))
        return self

    def find_adjacent(self, nodes):
        result = set()
        for node in nodes:
            result |= self.edges[node]
        return result

    def find_centre(self):
        corners = {k for k, v in self.edge_counts.items() if v == 2}
        edges = {k for k, v in self.edge_counts.items() if v == 3}
        visited = corners | edges
        unvisited = set(self.edges.keys()) - visited

        # Step in to the interior nodes that are reachable from the edges, and
        # keep doing so until only node has not been visited, that one should
        # be the centre node.
        while len(unvisited) > 1:
            new = self.find_adjacent(edges) - visited
            edges = new
            visited.update(new)
            unvisited -= new

        assert len(unvisited) == 1
        return tuple(unvisited)[0]

    def create_grid(self):
        """Construct an arbitrary coordinate system for the nodes.

        The corner node with the lowest ID will be (0, 0) and the distance
        between adjacent nodes will be 1.
        """
        coords = {}
        grid = {}
        corners = {k for k, v in self.edge_counts.items() if v == 2}
        edges = {k for k, v in self.edge_counts.items() if v == 3}
        outer = corners | edges
        zero = min(corners)
        coords[zero] = (0, 0)
        grid[(0, 0)] = zero
        visited = {zero}
        logging.debug(f"Top-left corner designated as {zero}")
        size = (len(edges) // 4) + 2
        logging.debug(f"Grid size is {size}")

        # Walk the top edge, beginning with the lowest ID neighbour of the
        # top-left corner and assigning it the position to the right of the
        # corner (1, 0).
        node = min(self.edges[zero])
        coords[node] = (1, 0)
        grid[(1, 0)] = node
        visited.add(node)
        for x in range(2, size):
            nodes = (self.edges[node] & outer) - visited
            assert len(nodes) == 1
            node = tuple(nodes)[0]
            coords[node] = (x, 0)
            grid[(x, 0)] = node
            visited.add(node)

        # Now, we can scan row by row in reading order, assigning the only
        # unvisited neighbour of each node to the position below it.
        for y in range(size - 1):
            for x in range(size):
                node = grid[(x, y)]
                neighbours = self.edges[node] - visited
                assert len(neighbours) == 1
                lower = tuple(neighbours)[0]
                pos = (x, y + 1)
                coords[lower] = pos
                grid[pos] = lower
                visited.add(lower)

        assert len(coords) == len(grid)
        assert len(coords) == size ** 2

        self.coords = coords
        self.grid = grid

    def rotate_coordinates(self, coords):
        maximum = self.size - 1
        return tuple((maximum - y, x) for x, y in coords)

    def vertical_flip(self, coords):
        maximum = self.size - 1
        return tuple((x, maximum - y) for x, y in coords)

    def horizontal_flip(self, coords):
        maximum = self.size - 1
        return tuple((maximum - x, y) for x, y in coords)

    def align_coordinates(self, target, controls):
        # Add the target to the coordinates list, so that it gets transformed
        # along with the control points.
        coords = tuple(self.coords[x] for x in (1, 2, 3, target))
        control_dx = controls[1][0] - controls[0][0]
        control_dy = controls[1][1] - controls[0][1]
        logging.debug(f"delta control 1 -> 2 is {(control_dx, control_dy)}")

        dx = coords[1][0] - coords[0][0]
        dy = coords[1][1] - coords[0][1]
        logging.debug(f"delta coord 1 -> 2 is {(dx, dy)}")

        if abs(dx) == abs(control_dy) and abs(dy) == abs(control_dx):
            coords = self.rotate_coordinates(coords)
            dx = coords[1][0] - coords[0][0]
            dy = coords[1][1] - coords[0][1]

        assert abs(dx) == abs(control_dx)
        assert abs(dy) == abs(control_dy)

        if dx != control_dx:
            coords = self.horizontal_flip(coords)
        if dy != control_dy:
            coords = self.vertical_flip(coords)

        dx = coords[1][0] - coords[0][0]
        dy = coords[1][1] - coords[0][1]
        assert dx == control_dx
        assert dy == control_dy

        dx = controls[0][0] - coords[0][0]
        dy = controls[0][1] - coords[0][1]
        return tuple((x + dx, y + dy) for x, y in coords)

    def get_coordinates(self, light, controls):
        """Find the coordinates of `light`, given a set of control points.

        `controls` should be a sequence that contains the coordinates of light
        IDs 1, 2 and 3. The grid will be oriented to align those control points
        and the coordinates of the target light will be identified relative to
        them.
        """
        self.create_grid()
        coords = self.align_coordinates(light, controls)
        return coords[3]


def shift_coords(coords, controls):
    dx = controls[0][0] - coords[0][0]
    dy = controls[0][1] - coords[0][1]
    return ((x + dx, y + dy) for x, y in coords)


def parse(stream) -> str:
    return Graph().parse(stream)


def run(stream, test: bool = False):
    with timing("Part 1"):
        graph = parse(stream)
        result1 = graph.find_centre()

    with timing("Part 2"):
        if test:
            target = 7
            controls = ((11, 20), (10, 22), (12, 20))
        else:
            target = 2026
            controls = ((47, 30), (29, 59), (56, 35))
        result2 = graph.get_coordinates(target, controls)

    return (result1, result2)
