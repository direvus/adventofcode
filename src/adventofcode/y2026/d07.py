"""Advent of Code 2026

Day 7: Lava Flows

https://adventofcode.com/2026/day/7
"""
import logging  # noqa: F401
import re
from collections import defaultdict
from operator import add

from adventofcode.util import timing


RE_AT = re.compile(r'^([A-Z]+) is at (\d+),(\d+)$')
RE_FROM = re.compile(r'^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$')
RE_BETWEEN = re.compile(r'^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$')


class Graph:
    def __init__(self):
        self.nodes = {}
        self.depends = defaultdict(set)

    def parse(self, stream):
        for line in stream:
            line = line.strip()
            m = RE_AT.search(line)
            if m:
                node, x, y = m.groups()
                x = int(x)
                y = int(y)
                self.nodes[node] = Node((x, y))
                continue

            m = RE_FROM.search(line)
            if m:
                node, x, y, src = m.groups()
                x = int(x)
                y = int(y)
                self.depends[node] = {src}
                self.nodes[node] = FromNode(src, x, y)
                continue

            m = RE_BETWEEN.search(line)
            if m:
                node, a, b = m.groups()
                self.depends[node] = {a, b}
                self.nodes[node] = BetweenNode(a, b)
                continue

            raise ValueError(f"Line '{line}' did not match any pattern")
        return self

    def get_coords(self, node):
        return self.nodes[node].get_coords(self)


class Node:
    coords = None

    def __init__(self, coords):
        self.coords = coords

    def resolve_coords(self, graph):
        raise NotImplementedError()

    def get_coords(self, graph):
        if self.coords:
            return self.coords

        self.coords = self.resolve_coords(graph)
        return self.coords


class FromNode(Node):
    def __init__(self, source, x, y):
        self.source = source
        self.move = (x, y)

    def resolve_coords(self, graph):
        source_coords = graph.get_coords(self.source)
        return tuple(map(add, source_coords, self.move))


class BetweenNode(Node):
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def resolve_coords(self, graph):
        a = graph.get_coords(self.a)
        b = graph.get_coords(self.b)
        return tuple((a[i] + b[i]) // 2 for i in range(2))


def parse(stream) -> str:
    return Graph().parse(stream)


def run(stream, test: bool = False):
    with timing("Part 1"):
        graph = parse(stream)
        result1 = graph.get_coords('SHOVEL')

    with timing("Part 2"):
        result2 = 0

    return (result1, result2)
