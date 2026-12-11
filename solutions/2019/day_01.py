#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.fuel_calculator import FuelCalculator


@timed_solution(year=2019, day=1, part=1)
def part_one() -> int:
    calculator = FuelCalculator("2019/day-1.txt")
    return calculator.total_fuel(compounded=False)


@timed_solution(year=2019, day=1, part=2)
def part_two() -> int:
    calculator = FuelCalculator("2019/day-1.txt")
    return calculator.total_fuel(compounded=True)


if __name__ == "__main__":
    part_one()
    part_two()
