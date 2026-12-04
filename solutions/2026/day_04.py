#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.barcode_printer import BarcodePrinter


@timed_solution(year=2026, day=4, part=1)
def part_one() -> int:
    printer = BarcodePrinter("2026/day-4.txt")
    return printer.number_of_instructions(ignore_newlines=False)


@timed_solution(year=2026, day=4, part=2)
def part_two() -> int:
    printer = BarcodePrinter("2026/day-4.txt")
    return printer.number_of_instructions(ignore_newlines=True)


if __name__ == "__main__":
    part_one()
    part_two()
