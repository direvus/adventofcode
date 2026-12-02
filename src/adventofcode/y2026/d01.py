"""Advent of Code 2026

Day 1: Dusty Shed

https://adventofcode.com/2026/day/1
"""
import logging  # noqa: F401
from collections import Counter
from functools import reduce
from operator import mul

from adventofcode.util import timing


def parse(stream) -> list[int]:
    return [int(line.strip()) for line in stream]


def run(stream, test: bool = False):
    with timing("Part 1"):
        parsed = parse(stream)
        counter = Counter(parsed)
        common = [a for a, b in counter.most_common(3)]
        result1 = reduce(mul, common)

    with timing("Part 2"):
        rare = [a for a, b in counter.most_common()[-3:]]
        result2 = reduce(mul, rare)

    return (result1, result2)
