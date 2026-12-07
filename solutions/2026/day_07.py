#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.location_instructions import LocationInstructions


@timed_solution(year=2026, day=7, part=1)
def part_one() -> tuple[int, int]:
    locations = LocationInstructions("2026/day-7.txt")
    return locations.coordinates("SHOVEL", method="naive")


@timed_solution(year=2026, day=7, part=1)
def part_two() -> tuple[int, int]:
    locations = LocationInstructions("2026/day-7.txt")
    return locations.coordinates("X", method="linalg")


if __name__ == "__main__":
    part_one()
    part_two()
