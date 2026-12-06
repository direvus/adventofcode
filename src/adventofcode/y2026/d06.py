"""Advent of Code 2026

Day 6: Obscured Airfield

https://adventofcode.com/2026/day/6
"""
import logging  # noqa: F401
from collections import defaultdict

from adventofcode.util import timing


class Graph:
    def __init__(self):
        self.edges = defaultdict(set)
        self.edge_counts = defaultdict(lambda: 0)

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


def parse(stream) -> str:
    return Graph().parse(stream)


def run(stream, test: bool = False):
    with timing("Part 1"):
        graph = parse(stream)
        result1 = graph.find_centre()

    with timing("Part 2"):
        result2 = 0

    return (result1, result2)
