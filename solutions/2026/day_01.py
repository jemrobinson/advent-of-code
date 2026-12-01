#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.id_counter import IDCounter


@timed_solution(year=2026, day=1, part=1)
def part_one() -> int:
    counter = IDCounter("2026/day-1.txt")
    return counter.most_common(n=3)


@timed_solution(year=2026, day=1, part=2)
def part_two() -> int:
    counter = IDCounter("2026/day-1.txt")
    return counter.least_common(n=3)


if __name__ == "__main__":
    part_one()
    part_two()
