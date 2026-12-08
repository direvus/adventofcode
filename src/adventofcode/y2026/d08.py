"""Advent of Code 2026

Day 8: Word Pass

https://adventofcode.com/2026/day/8
"""
import logging  # noqa: F401

from adventofcode.util import timing


def parse(stream) -> tuple[str, int, int]:
    values = tuple(line.strip().split(': ')[1] for line in stream)
    return values[0], int(values[1]), int(values[2])


def do_step(seq, step):
    i = step - 1
    sub = seq[i:i + step]
    seq.extend(reversed(sub))
    return seq


def find_password(seed, start, length):
    seq = list(seed)
    end = start + length
    step = 1
    while len(seq) < end:
        do_step(seq, step)
        step += 1
    i = start - 1
    return ''.join(seq[i:i + length])


def run(stream, test: bool = False):
    with timing("Part 1"):
        seed, start, length = parse(stream)
        result1 = find_password(seed, start, length)
        assert len(result1) == length

    with timing("Part 2"):
        result2 = 0

    return (result1, result2)
