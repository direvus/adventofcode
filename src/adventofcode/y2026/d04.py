"""Advent of Code 2026

Day 4: Perilous Pier

https://adventofcode.com/2026/day/4
"""
import logging  # noqa: F401
import math
import re

from collections import Counter

from adventofcode.util import timing


def parse(stream) -> str:
    return [line.strip() for line in stream]


def is_valid(code, size):
    length = len(code)
    sub = list(code[:size])
    for i, c in enumerate(code[size:]):
        j = i % size
        a = sub[j]
        if c != '?' and a != c:
            if a == '?':
                sub[j] = c
            else:
                return False
    return True


def count_instructions(code):
    counter = Counter(code)
    num = len(counter)
    qs = counter.get('?', 0)
    if qs > 0:
        num -= 1
    if num < 2:
        logging.debug(f"{code} shortcut out for 1")
        return 1
    # Disregard trailing question marks
    trim = code.rstrip('?')
    length = len(trim)
    
    pat = re.compile('^' + trim.replace('?', '.'))
    for size in range(num, length + 1):
        if is_valid(trim, size):
            logging.debug(f"{trim} for {size}")
            return size
    return length


def count_all_instructions(codes):
    return sum(count_instructions(x) for x in codes)


def run(stream, test: bool = False):
    with timing("Part 1"):
        parsed = parse(stream)
        result1 = count_all_instructions(parsed)

    with timing("Part 2"):
        code = ''.join(parsed)
        result2 = count_instructions(code)

    return (result1, result2)
