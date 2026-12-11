"""Advent of Code 2026

Day 11: Sprawling Warehouse

https://adventofcode.com/2026/day/11
"""
import logging  # noqa: F401

from adventofcode.util import timing
from adventofcode import assembly


OPCODES = {
        '+': 'acc+',
        '-': 'acc-',
        }


class Computer(assembly.Computer):
    registers = {'acc': 0}

    def __init__(self, registers=None, instructions=None):
        if instructions is None:
            instructions = {
                    'acc+': self.do_acc_add,
                    'acc-': self.do_acc_sub,
                    }
        super().__init__(registers, instructions)

    def has_condition(self, condition=None, compare=None):
        acc = self.registers['acc']
        return (condition is None or
                condition == '<' and acc < compare or
                condition == '>' and acc > compare)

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


def parse(stream) -> str:
    result = []
    for line in stream:
        words = line.strip().split()
        operator = words[3]
        opcode = OPCODES[operator]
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
        result.append((opcode, operands))
    return result


def run(stream, test: bool = False):
    with timing("Part 1"):
        program = parse(stream)
        computer = Computer({'acc': 2026})
        computer.load_program(program)
        computer.run()
        result1 = computer.registers['acc']

    with timing("Part 2"):
        result2 = 0

    return (result1, result2)
