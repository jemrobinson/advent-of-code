#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.forest_grid import ForestGrid


@timed_solution(year=2026, day=3, part=1)
def part_one() -> int:
    forest = ForestGrid("2026/day-3.txt")
    return forest.count_squares(aligned=True)


@timed_solution(year=2026, day=3, part=2)
def part_two() -> int:
    forest = ForestGrid("2026/day-3.txt")
    return forest.count_squares(aligned=False)

if __name__ == "__main__":
    part_one()
    part_two()

