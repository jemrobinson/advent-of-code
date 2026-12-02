#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.rainbow_waypoints import RainbowWaypoints


@timed_solution(year=2026, day=1, part=1)
def part_one() -> int:
    waypoints = RainbowWaypoints("2026/day-2.txt")
    return waypoints.distance()


@timed_solution(year=2026, day=1, part=2)
def part_two() -> int:
    waypoints = RainbowWaypoints("2026/day-2.txt")
    return waypoints.max_distance()


if __name__ == "__main__":
    part_one()
    part_two()
