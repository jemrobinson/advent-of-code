#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.password_validator import PasswordValidator


@timed_solution(year=2019, day=4, part=1)
def part_one() -> int:
    validator = PasswordValidator("2019/day-4.txt")
    return validator.n_adjacent_increasing()


@timed_solution(year=2019, day=4, part=2)
def part_two() -> int:
    validator = PasswordValidator("2019/day-4.txt")
    return validator.n_adjacent_increasing_with_pair()


if __name__ == "__main__":
    part_one()
    part_two()
