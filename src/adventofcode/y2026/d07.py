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
        self.aliases = defaultdict(set)
        self.parallels = set()
        self.parallel_queue = []

    def add_rule(self, node, rule):
        self.rules[node].append(rule)

        for other, rules in self.rules.items():
            if other == node:
                continue
            for r in rules:
                if type(rule) is type(r) and rule.is_equivalent(r):
                    self.aliases[node].add(other)
                    self.aliases[other].add(node)

                elif isinstance(rule, FromRule) and isinstance(r, FromRule):
                    parallel = (node, rule.source, other, r.source, r.move)
                    if rule.move == r.move and parallel not in self.parallels:
                        self.parallels.add(parallel)
                        self.parallel_queue.append(parallel)

    def set_coords(self, node, coords):
        if node in self.coords:
            return
        self.coords[node] = coords
        for alias in self.aliases.get(node, []):
            self.set_coords(alias, coords)

    def parse(self, stream):
        # Set up a separate dict for lower priority rules. We'll merge them
        # into the main ruleset at the end of the loop.
        defer = defaultdict(list)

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
                self.add_rule(node, FromRule(line, src, x, y))
                defer[src].append(FromRule(line, node, -x, -y))
                continue

            m = RE_BETWEEN.search(line)
            if m:
                node, a, b = m.groups()
                self.add_rule(node, BetweenRule(line, a, b))
                defer[a].append(OppositeRule(line, node, b))
                defer[b].append(OppositeRule(line, node, a))
                continue

            raise ValueError(f"Line `{line}` did not match any pattern")

        # Merge in the deferred rules
        while len(defer):
            node, rules = defer.popitem()
            for rule in rules:
                self.add_rule(node, rule)

        # Convert parallels into rules
        while self.parallel_queue:
            a, b, c, d, move = self.parallel_queue.pop()
            if a in self.aliases[c]:
                self.aliases[d].add(b)
                self.aliases[b].add(d)
                continue
            elif b in self.aliases[d]:
                self.aliases[a].add(c)
                self.aliases[c].add(a)
                continue

            # ABDC forms a parallelogram. If there is a between rule for both
            # AC and BD, then we know that the line connecting the midpoints
            # for AC and BD has the same move as AB and CD.
            mid_ac = self.get_midpoint(a, c)
            mid_bd = self.get_midpoint(b, d)
            if mid_ac and mid_bd:
                x, y = move
                line = f"{mid_ac} is {x},{y} from {mid_bd} (by parallelogram)"
                self.add_rule(mid_ac, FromRule(line, mid_bd, x, y))
                self.add_rule(mid_bd, FromRule(line, mid_ac, -x, -y))

        # Convert aliases into rules for searching
        for node, aliases in self.aliases.items():
            for alias in aliases:
                line = f"{node} is equivalent to {alias}"
                self.rules[node].append(AliasRule(line, alias))
                if alias in self.coords:
                    self.set_coords(node, self.coords[alias])

        return self

    def get_midpoint(self, a, b):
        """Return the node that lies on the midpoint between A and B.

        Return None if we don't have a rule that identifies the midpoint.
        """
        for rule in self.rules[a]:
            if isinstance(rule, OppositeRule) and rule.opposite == b:
                return rule.centre
        return None

    def get_coords(self, node):
        if node in self.coords:
            if node in self.search:
                del self.search[node]
            return self.coords[node]

        for rule in self.rules.get(node, []):
            # Cycle prevention -- if we are already trying to resolve this
            # rule, skip it.
            line = rule.line
            if line in self.search.get(node, ()):
                continue

            self.search[node].add(line)
            coords = rule.get_coords(self)
            if coords is not None:
                if node not in self.coords:
                    logging.debug(f"Located {node} at {coords} via {line}")
                self.set_coords(node, coords)
                if node in self.search:
                    del self.search[node]
                return coords
        return None

    def get_coords_with_retries(self, node, limit=5):
        for n in range(limit):
            self.search.clear()
            coords = self.get_coords(node)
            if coords is not None:
                return coords
        return None


class Rule:
    def get_coords(self, graph):
        raise NotImplementedError()


class FromRule(Rule):
    def __init__(self, line, source, x, y):
        self.line = line
        self.source = source
        self.move = (x, y)

    def get_coords(self, graph):
        source_coords = graph.get_coords(self.source)
        if source_coords is None:
            return None
        return tuple(map(add, source_coords, self.move))

    def is_equivalent(self, other):
        return self.source == other.source and self.move == other.move


class BetweenRule(Rule):
    def __init__(self, line, a, b):
        self.line = line
        self.a = a
        self.b = b

    def get_coords(self, graph):
        a = graph.get_coords(self.a)
        b = graph.get_coords(self.b)
        if a is None or b is None:
            return None
        return tuple((a[i] + b[i]) / 2 for i in range(2))

    def is_equivalent(self, other):
        fields = (self.a, self.b)
        return fields == (other.a, other.b) or fields == (other.b, other.a)


class OppositeRule(Rule):
    def __init__(self, line, centre, opposite):
        self.line = line
        self.centre = centre
        self.opposite = opposite

    def get_coords(self, graph):
        centre = graph.get_coords(self.centre)
        opposite = graph.get_coords(self.opposite)
        if centre is None or opposite is None:
            return None
        delta = tuple(map(sub, centre, opposite))
        result = tuple(map(add, centre, delta))
        return result

    def is_equivalent(self, other):
        return (self.centre, self.opposite) == (other.centre, other.opposite)


class AliasRule(Rule):
    def __init__(self, line, other):
        self.line = line
        self.other = other

    def get_coords(self, graph):
        coords = graph.get_coords(self.other)
        if coords is None:
            return None
        return coords

    def is_equivalent(self, other):
        return self.other == other.other


def parse(stream) -> str:
    return Graph().parse(stream)


def format_result(result):
    if result is None:
        return None
    return ','.join(map(str, map(int, result)))


def run(stream, test: bool = False):
    with timing("Part 1"):
        graph = parse(stream)
        result1 = format_result(graph.get_coords('SHOVEL'))

    with timing("Part 2"):
        if test:
            # Part 2 doesn't work with the example input
            result2 = None
        else:
            result2 = format_result(graph.get_coords_with_retries('X'))

    return (result1, result2)
