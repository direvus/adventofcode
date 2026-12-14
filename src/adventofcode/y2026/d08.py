"""Advent of Code 2026

Day 8: Word Pass

https://adventofcode.com/2026/day/8
"""
import logging  # noqa: F401
import math

from adventofcode.util import timing


def parse(stream) -> tuple[str, int, int]:
    values = tuple(line.strip().split(': ')[1] for line in stream)
    return values[0], int(values[1]), int(values[2])


def do_step(seq, step):
    i = step - 1
    sub = seq[i:i + step]
    seq.extend(reversed(sub))
    return seq


def get_step(seed_length, target_length):
    return int(round(math.sqrt((target_length - seed_length) * 2)))


def get_previous_position(seed_length: int, position: int) -> int:
    step = get_step(seed_length, position)
    length = int((step ** 2 + step) / 2 + seed_length)
    dist = length - position
    return step + dist


def get_seed_position(seed_length: int, position: int) -> int:
    p = position
    while p > seed_length:
        p = get_previous_position(seed_length, p)
    return p


def get_seed_positions(seed_length: str, positions: list[int]) -> tuple[int]:
    return tuple(get_seed_position(seed_length, p) for p in positions)


def find_password(seed, start, length):
    positions = tuple(range(start, start + length))
    seed_positions = get_seed_positions(len(seed), positions)
    chars = tuple(seed[i - 1] for i in seed_positions)
    return ''.join(chars)


def run(stream, test: bool = False):
    with timing("Part 1"):
        seed, start, length = parse(stream)
        result1 = find_password(seed, start, length)

    with timing("Part 2"):
        start2 = 100000000000000 + start
        result2 = find_password(seed, start2, length)

    return (result1, result2)
