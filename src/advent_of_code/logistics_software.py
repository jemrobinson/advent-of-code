from dataclasses import dataclass
from functools import reduce
from typing import Self

from advent_of_code.data_loaders import load_file_as_lines


@dataclass(frozen=True)
class Instruction:
    sign: int
    increment: int
    comparator: str | None = None
    switch: int = 0

    @classmethod
    def from_line(cls, line: str) -> Self:
        logic = line.split("if")
        match logic[0].split():
            case ["acc", "=", "acc", "+", x]:
                sign, increment = 1, int(x)
            case ["acc", "=", x, "-", "acc"]:
                sign, increment = -1, int(x)
            case _:
                msg = f"Could not parse instruction: {logic[0]!r}"
                raise ValueError(msg)
        if len(logic) > 1:
            match logic[1].split():
                case ["acc", "<", y]:
                    comparator, switch = "<", int(y)
                case ["acc", ">", y]:
                    comparator, switch = ">", int(y)
                case _:
                    msg = f"Could not parse instruction: {logic[1]!r}"
                    raise ValueError(msg)
        else:
            comparator, switch = None, 0
        return cls(sign, increment, comparator, switch)

    def __call__(self, acc: int) -> int:
        if not self.condition(acc):
            return acc
        return self.operation(acc)

    def condition(self, acc: int) -> bool:
        if self.comparator == "<":
            return acc < self.switch
        if self.comparator == ">":
            return acc > self.switch
        return True

    def operation(self, acc: int) -> int:
        return self.sign * acc + self.increment


class LogisticsSoftware:
    def __init__(self, filename: str) -> None:
        self.instructions = [
            Instruction.from_line(line)
            for line in load_file_as_lines(filename)
            if line.strip()
        ]

    def find_location(self, item: int) -> int:
        return reduce(
            lambda acc, instruction: instruction(acc), self.instructions, item
        )
