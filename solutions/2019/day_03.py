#! /usr/bin/env python3
from advent_of_code.aoc_solution import timed_solution
from advent_of_code.wire_intersections import WireIntersections


@timed_solution(year=2019, day=3, part=1)
def part_one() -> int:
    wire_map = WireIntersections("2019/day-3.txt")
    return wire_map.path_to_closest_intersection()


@timed_solution(year=2019, day=3, part=2)
def part_two() -> int:
    wire_map = WireIntersections("2019/day-3.txt")
    return wire_map.path_to_shortest_intersection()


if __name__ == "__main__":
    part_one()
    part_two()
