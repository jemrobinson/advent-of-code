#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.fancy_microwave import FancyMicrowave


@timed_solution(year=2026, day=5, part=1)
def part_one() -> int:
    microwave = FancyMicrowave("2026/day-5.txt")
    return microwave.reachable_sum(n_button_presses=3)


if __name__ == "__main__":
    part_one()
