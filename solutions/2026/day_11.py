#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.logistics_software import LogisticsSoftware


@timed_solution(year=2026, day=11, part=1)
def part_one() -> int:
    software = LogisticsSoftware("2026/day-11.txt")
    return software.find_location(2026)


@timed_solution(year=2026, day=11, part=2)
def part_two() -> int:
    software = LogisticsSoftware("2026/day-11.txt")
    return software.count_locations_backwards(2026)


if __name__ == "__main__":
    part_one()
    part_two()
