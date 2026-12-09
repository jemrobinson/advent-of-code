#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.soft_serve_machine import SoftServeMachine


@timed_solution(year=2026, day=9, part=1)
def part_one() -> int:
    machine = SoftServeMachine("2026/day-9.txt")
    return machine.printing_time_unambiguous()


@timed_solution(year=2026, day=9, part=2)
def part_two() -> int:
    machine = SoftServeMachine("2026/day-9.txt")
    return machine.printing_time_full()


if __name__ == "__main__":
    part_one()
    part_two()
