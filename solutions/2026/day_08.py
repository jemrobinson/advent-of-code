#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.neutrino_collector import NeutrinoCollector


@timed_solution(year=2026, day=8, part=1)
def part_one() -> str:
    collector = NeutrinoCollector("2026/day-8.txt")
    return collector.password(method="build")


@timed_solution(year=2026, day=8, part=2)
def part_two() -> str:
    collector = NeutrinoCollector("2026/day-8.txt", offset=100000000000000)
    return collector.password(method="search")


if __name__ == "__main__":
    part_one()
    part_two()
