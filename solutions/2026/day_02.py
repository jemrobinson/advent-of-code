#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.rainbow_waypoints import RainbowWaypoints


@timed_solution(year=2026, day=1, part=1)
def part_one() -> int:
    waypoints = RainbowWaypoints("2026/day-2.txt")
    return waypoints.distances()[0]


if __name__ == "__main__":
    part_one()
