"""Advent of Code 2026

Day 2: Fulminating Farmland

https://adventofcode.com/2026/day/2
"""
import logging  # noqa: F401
from collections import Counter

from adventofcode.util import timing


WAYPOINTS = 'roygbv'
WAYPOINT_LENGTH = len(WAYPOINTS)
WAYPOINT_INDEX = {x: i for i, x in enumerate(WAYPOINTS)}


def parse(stream) -> str:
    return stream.readline().strip()


def get_distance(position, target):
    result = target - position
    return result if result > 0 else result + WAYPOINT_LENGTH


def get_total_distance(program):
    result = 0
    pos = 0
    for target in program:
        i = WAYPOINT_INDEX[target]
        result += get_distance(pos, i)
        pos = i
    return result


def get_rearranged_distance(program):
    counter = Counter(program)
    result = 0
    pos = 0
    # Arrange target options in order of preference
    options_index = tuple(
        str(tuple(reversed(WAYPOINTS[i:] + WAYPOINTS[:i])))
        for i in range(1, WAYPOINT_LENGTH + 1))

    for _ in range(len(program)):
        options = options_index[pos]
        for option in options:
            if counter[option] > 0:
                target = WAYPOINT_INDEX[option]
                result += get_distance(pos, target)
                pos = target
                counter[option] -= 1
                break
    return result


def run(stream, test: bool = False):
    with timing("Part 1"):
        parsed = parse(stream)
        result1 = get_total_distance(parsed)

    with timing("Part 2"):
        result2 = get_rearranged_distance(parsed)

    return (result1, result2)
