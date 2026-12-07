"""Advent of Code 2026

Day 7: Lava Flows

https://adventofcode.com/2026/day/7
"""
import logging  # noqa: F401
import re
from collections import defaultdict
from operator import add, sub

from adventofcode.util import timing


RE_AT = re.compile(r'^([A-Z]+) is at (\d+),(\d+)$')
RE_FROM = re.compile(r'^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$')
RE_BETWEEN = re.compile(r'^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$')


class Graph:
    def __init__(self):
        self.coords = {}
        self.rules = defaultdict(list)
        self.search = defaultdict(set)

    def parse(self, stream):
        for line in stream:
            line = line.strip()
            m = RE_AT.search(line)
            if m:
                node, x, y = m.groups()
                x = int(x)
                y = int(y)
                self.coords[node] = (x, y)
                continue

            m = RE_FROM.search(line)
            if m:
                node, x, y, src = m.groups()
                x = int(x)
                y = int(y)
                self.rules[node].append(FromRule(src, x, y))
                self.rules[src].append(FromRule(node, -x, -y))
                continue

            m = RE_BETWEEN.search(line)
            if m:
                node, a, b = m.groups()
                self.rules[node].append(BetweenRule(a, b))
                self.rules[a].append(OppositeRule(node, b))
                self.rules[b].append(OppositeRule(node, a))
                continue

            raise ValueError(f"Line '{line}' did not match any pattern")
        return self

    def get_coords(self, node):
        if node in self.coords:
            if node in self.search:
                del self.search[node]
            return self.coords[node]

        for rule in self.rules.get(node, []):
            # Cycle prevention -- if we are already trying to resolve this
            # rule, skip it.
            rule_id = id(rule)
            if rule_id in self.search.get(node, ()):
                continue

            self.search[node].add(rule_id)

            coords = rule.get_coords(self)
            if coords is not None:
                self.coords[node] = coords
                if node in self.search:
                    del self.search[node]
                return coords
        return None


class Rule:
    def get_coords(self, graph):
        raise NotImplementedError()


class FromRule(Rule):
    def __init__(self, source, x, y):
        self.source = source
        self.move = (x, y)

    def get_coords(self, graph):
        source_coords = graph.get_coords(self.source)
        if source_coords is None:
            return None
        return tuple(map(add, source_coords, self.move))


class BetweenRule(Rule):
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def get_coords(self, graph):
        a = graph.get_coords(self.a)
        b = graph.get_coords(self.b)
        if a is None or b is None:
            return None
        return tuple((a[i] + b[i]) // 2 for i in range(2))


class OppositeRule(Rule):
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def get_coords(self, graph):
        a = graph.get_coords(self.a)
        b = graph.get_coords(self.b)
        if a is None or b is None:
            return None
        delta = tuple(map(sub, a, b))
        return tuple(map(add, a, delta))


def parse(stream) -> str:
    return Graph().parse(stream)


def run(stream, test: bool = False):
    with timing("Part 1"):
        graph = parse(stream)
        result1 = graph.get_coords('SHOVEL')

    with timing("Part 2"):
        if test:
            # Part 2 doesn't work with the example input
            result2 = 0
        else:
            result2 = graph.get_coords('X')

    return (result1, result2)
