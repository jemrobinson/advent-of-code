#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.intcode_computer import IntcodeComputer


@timed_solution(year=2019, day=2, part=1)
def part_one() -> int:
    computer = IntcodeComputer("2019/day-2.txt")
    return computer.output_values(12, 2)[0]


@timed_solution(year=2019, day=2, part=2)
def part_two() -> int:
    computer = IntcodeComputer("2019/day-2.txt")
    return computer.target_output(19690720)


if __name__ == "__main__":
    part_one()
    part_two()
