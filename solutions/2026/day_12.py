#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.recursive_warehouse import RecursiveWarehouse


@timed_solution(year=2026, day=12, part=1)
def part_one() -> int:
    warehouse = RecursiveWarehouse("2026/day-12.txt")
    return warehouse.fewest_steps(n_expansions=8)


if __name__ == "__main__":
    part_one()
