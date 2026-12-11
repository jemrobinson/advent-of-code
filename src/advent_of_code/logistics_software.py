from dataclasses import dataclass
from functools import reduce
from typing import Self

from advent_of_code.data_loaders import load_file_as_lines


@dataclass(frozen=True)
class Interval:
    start: int
    end: int

    def is_valid(self) -> bool:
        return self.start <= self.end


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

    def backwards(self, outputs: list[Interval]) -> list[Interval]:
        inputs = []
        # Without a condition, we can just reverse the operation
        if self.comparator is None:
            inputs.extend(self.operation_backwards(output) for output in outputs)
        # Otherwise branch on whether the input passes or fails the condition
        else:
            for output in outputs:
                # An input that fails the condition just returns the output
                _, failed = self.condition_interval(output)
                if failed is not None:
                    inputs.append(failed)
                # For inputs that pass the condition we need to run the backwards step
                input_ = self.operation_backwards(output)
                passed, _ = self.condition_interval(input_)
                if passed is not None:
                    inputs.append(passed)
        return inputs

    def condition(self, acc: int) -> bool:
        if self.comparator == "<":
            return acc < self.switch
        if self.comparator == ">":
            return acc > self.switch
        return True

    def condition_interval(
        self, interval: Interval
    ) -> tuple[Interval | None, Interval | None]:
        """Return a tuple of (passed, failed) intervals after applying the condition."""
        if self.comparator == "<":
            passed = Interval(interval.start, min(interval.end, self.switch - 1))
            failed = Interval(max(interval.start, self.switch), interval.end)
        elif self.comparator == ">":
            passed = Interval(max(interval.start, self.switch + 1), interval.end)
            failed = Interval(interval.start, min(interval.end, self.switch))
        else:
            passed = interval
            failed = Interval(0, -1)
        return (
            passed if passed.is_valid() else None,
            failed if failed.is_valid() else None,
        )

    def operation(self, acc: int) -> int:
        return self.sign * acc + self.increment

    def operation_backwards(self, output: Interval) -> Interval:
        return Interval(
            *sorted(
                (
                    (output.start - self.increment) * self.sign,
                    (output.end - self.increment) * self.sign,
                )
            )
        )


class LogisticsSoftware:
    def __init__(self, filename: str) -> None:
        self.instructions = [
            Instruction.from_line(line)
            for line in load_file_as_lines(filename)
            if line.strip()
        ]

    def count_locations_backwards(self, target: int) -> int:
        intervals = [Interval(target, target)]
        for instruction in reversed(self.instructions):
            backwards = instruction.backwards(intervals)
            # Merge overlapping intervals
            intervals = []
            for interval in sorted(backwards, key=lambda intv: intv.start):
                if intervals and interval.start <= intervals[-1].end + 1:
                    last = intervals.pop()
                    intervals.append(Interval(last.start, max(last.end, interval.end)))
                else:
                    intervals.append(interval)
        return sum(interval.end - interval.start + 1 for interval in intervals)

    def find_location(self, item: int) -> int:
        return reduce(
            lambda acc, instruction: instruction(acc), self.instructions, item
        )
