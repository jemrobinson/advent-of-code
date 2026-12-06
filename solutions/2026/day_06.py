#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.control_tower import ControlTower


@timed_solution(year=2026, day=6, part=1)
def part_one() -> int:
    tower = ControlTower("2026/day-6.txt")
    return tower.grid_centre()


if __name__ == "__main__":
    part_one()
