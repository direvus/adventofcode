"""Advent of Code 2026

Day 11: Sprawling Warehouse

https://adventofcode.com/2026/day/11
"""
import logging  # noqa: F401
from collections import deque

from adventofcode.util import timing
from adventofcode import assembly


def has_condition(value, condition=None, compare=None):
    return (condition is None or
            condition == '<' and value < compare or
            condition == '>' and value > compare)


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


def get_inputs(target, opcode, value, condition=None, compare=None):
    """Return all input that could yield `target` from one operation."""
    inputs = set()
    if opcode == '+':
        register = target - value
    elif opcode == '-':
        register = value - target

    if condition is None:
        inputs.add(register)
    else:
        if has_condition(register, condition, compare):
            inputs.add(register)

        if not has_condition(target, condition, compare):
            inputs.add(target)

    return inputs


def get_all_inputs(program, target):
    """Return all the possible inputs that could produce `target`."""
    result = set()
    program = tuple(reversed(program))
    size = len(program)
    queue = deque()
    queue.append((0, target))
    explored = set()
    while queue:
        node = queue.popleft()
        inst, out = node
        opcode, operands = program[inst]
        inputs = get_inputs(out, opcode, *operands)
        explored.add(node)
        inst += 1
        if inst < size:
            for value in inputs:
                new = (inst, value)
                if new in explored:
                    continue
                queue.append(new)
        else:
            result |= inputs

    return result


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
        inputs = get_all_inputs(program, 2026)
        result2 = len(inputs)

    return (result1, result2)
