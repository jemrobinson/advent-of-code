#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.control_tower import ControlTower


@timed_solution(year=2026, day=6, part=1)
def part_one() -> int:
    tower = ControlTower("2026/day-6.txt")
    return tower.grid_centre()


@timed_solution(year=2026, day=6, part=2)
def part_two() -> tuple[int, int]:
    tower = ControlTower("2026/day-6.txt")
    return tower.find_coordinates(2026, (47, 30), (29, 59), (56, 35))


if __name__ == "__main__":
    part_one()
    part_two()
