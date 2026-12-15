from advent_of_code.wire_intersections import WireIntersections


def test_part_one() -> None:
    wire_map_1 = WireIntersections("2019/day-3.test-1.txt")
    assert wire_map_1.path_to_closest_intersection() == 6
    wire_map_2 = WireIntersections("2019/day-3.test-2.txt")
    assert wire_map_2.path_to_closest_intersection() == 159
    wire_map_3 = WireIntersections("2019/day-3.test-3.txt")
    assert wire_map_3.path_to_closest_intersection() == 135


def test_part_two() -> None:
    wire_map_1 = WireIntersections("2019/day-3.test-1.txt")
    assert wire_map_1.path_to_shortest_intersection() == 30
    wire_map_2 = WireIntersections("2019/day-3.test-2.txt")
    assert wire_map_2.path_to_shortest_intersection() == 610
    wire_map_3 = WireIntersections("2019/day-3.test-3.txt")
    assert wire_map_3.path_to_shortest_intersection() == 410
