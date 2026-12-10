#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.crystal_maze import CrystalMaze


@timed_solution(year=2026, day=10, part=1)
def part_one() -> int:
    mazes = CrystalMaze("2026/day-10.txt")
    return mazes.minimum_instructions()


@timed_solution(year=2026, day=10, part=2)
def part_two() -> int:
    mazes = CrystalMaze("2026/day-10.txt")
    return mazes.minimum_broadcast_instructions()


if __name__ == "__main__":
    part_one()
    part_two()
