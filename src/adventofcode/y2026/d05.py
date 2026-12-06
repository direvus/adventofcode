"""Advent of Code 2026

Day 5: Rhythmic Factory

https://adventofcode.com/2026/day/5
"""
import logging  # noqa: F401
from itertools import product

from adventofcode.util import timing


class Button:
    def apply(self, value):
        raise NotImplementedError()


class Append(Button):
    number = 0

    def __init__(self, number):
        self.number = number

    def apply(self, value):
        if value == 0:
            return self.number
        return int(f"{value}{self.number}")


class Multiply(Button):
    number = 0

    def __init__(self, number):
        self.number = number

    def apply(self, value):
        return value * self.number


class Divide(Button):
    number = 0

    def __init__(self, number):
        self.number = number

    def apply(self, value):
        return value // self.number


class Replace(Button):
    subject = '0'
    replacement = '0'

    def __init__(self, subject, replacement):
        self.subject = str(subject)
        self.replacement = str(replacement)

    def apply(self, value):
        text = str(value)
        result = text.replace(self.subject, self.replacement)
        return int(result)


class Octal(Button):
    def apply(self, value):
        return int(oct(value)[2:])


class Backspace(Button):
    def apply(self, value):
        t = str(value)
        if len(t) <= 1:
            return 0
        return int(t[:-1])


def parse(stream) -> list[Button]:
    buttons = []
    for item in stream.readline().strip().split():
        item = item[1:-1]
        if item == 'bksp':
            buttons.append(Backspace())
        elif item == 'oct':
            buttons.append(Octal())
        elif '->' in item:
            buttons.append(Replace(item[0], item[-1]))
        elif '*' in item:
            buttons.append(Multiply(int(item[1:])))
        elif '/' in item:
            buttons.append(Divide(int(item[1:])))
        else:
            buttons.append(Append(int(item)))
    return buttons


def get_numbers(buttons, presses):
    result = set()
    for perm in product(buttons, repeat=presses):
        n = 0
        for button in perm:
            n = button.apply(n)
        result.add(n)
    return result


def get_all_numbers(buttons, max_presses):
    result = set()
    for p in range(1, max_presses + 1):
        result |= get_numbers(buttons, p)
    return result


def find_numbers(buttons, limit=10000):
    q = [0]
    result = {0}
    while q:
        value = q.pop()
        for button in buttons:
            n = button.apply(value)
            if n not in result and n < limit:
                result.add(n)
                q.append(n)
    return result


def run(stream, test: bool = False):
    with timing("Part 1"):
        parsed = parse(stream)
        result1 = sum(get_all_numbers(parsed, 3))

    with timing("Part 2"):
        result2 = sum(find_numbers(parsed))

    return (result1, result2)
