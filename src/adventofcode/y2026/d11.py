"""Advent of Code 2026

Day 11: Sprawling Warehouse

https://adventofcode.com/2026/day/11
"""
import logging  # noqa: F401
from operator import lt, gt

from adventofcode.util import timing
from adventofcode.spans import LinkedSpanSet
from adventofcode import assembly


COMPARISONS = {
        '<': lt,
        '>': gt,
        }


def has_condition(value, condition=None, compare=None):
    if condition is None:
        return True
    fn = COMPARISONS[condition]
    return fn(value, compare)


class Computer(assembly.Computer):
    registers = {'acc': 0}

    def __init__(self, registers=None, instructions=None):
        if instructions is None:
            instructions = {
                    '+': self.do_acc_add,
                    '-': self.do_acc_sub,
                    }
        super().__init__(registers, instructions)

    def has_condition(self, condition=None, compare=None):
        return has_condition(self.registers['acc'], condition, compare)

    def do_acc_add(self, value, condition=None, compare=None):
        acc = self.registers['acc']
        if self.has_condition(condition, compare):
            acc += value
            self.registers['acc'] = acc

    def do_acc_sub(self, value, condition=None, compare=None):
        acc = self.registers['acc']
        if self.has_condition(condition, compare):
            acc = value - acc
            self.registers['acc'] = acc


def filter_condition_spans(spanset, condition, compare, negate=False):
    if condition == '<':
        if negate:
            spanset.clamp_low(compare)
        else:
            spanset.clamp_high(compare - 1)
    elif condition == '>':
        if negate:
            spanset.clamp_high(compare)
        else:
            spanset.clamp_low(compare + 1)


def get_input_spans(targets, opcode, value, condition=None, compare=None):
    """Return all spans that could yield `targets` from one operation."""
    triggered = LinkedSpanSet()
    if opcode == '+':
        for span in targets.spans:
            triggered.add_span((x - value for x in span))
    elif opcode == '-':
        for span in targets.spans:
            triggered.add_span((value - x for x in span))

    if condition is None:
        return triggered

    filter_condition_spans(triggered, condition, compare)
    filter_condition_spans(targets, condition, compare, negate=True)
    targets.add_spanset(triggered)

    return targets


def count_all_inputs(program, target):
    """Return how many possible inputs could produce `target`."""
    results = LinkedSpanSet([(target, target)])
    program = tuple(reversed(program))
    size = len(program)

    for i in range(size):
        logging.debug(f"{i + 1}/{size}")
        opcode, operands = program[i]
        new = get_input_spans(results, opcode, *operands)
        results = new
    return results.total


def parse(stream) -> str:
    result = []
    for line in stream:
        words = line.strip().split()
        operator = words[3]
        operands = []
        if operator == '+':
            operands.append(int(words[4]))
        elif operator == '-':
            operands.append(int(words[2]))
        else:
            raise ValueError(f"Unrecognised operator `{operator}`.")

        if len(words) >= 9:
            condition = words[7]
            compare = int(words[8])
            operands.extend((condition, compare))
        result.append((operator, operands))
    return result


def run(stream, test: bool = False):
    with timing("Part 1"):
        program = parse(stream)
        computer = Computer({'acc': 2026})
        computer.load_program(program)
        computer.run()
        result1 = computer.registers['acc']

    with timing("Part 2"):
        result2 = count_all_inputs(program, 2026)

    return (result1, result2)
