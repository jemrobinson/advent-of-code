from advent_of_code.rainbow_waypoints import RainbowWaypoints


def test_part_one() -> None:
    waypoints_1 = RainbowWaypoints("2026/day-2.test-1.txt")
    assert waypoints_1.distance() == 11
    waypoints_2 = RainbowWaypoints("2026/day-2.test-2.txt")
    assert waypoints_2.distance() == 30
    waypoints_3 = RainbowWaypoints("2026/day-2.test-3.txt")
    assert waypoints_3.distance() == 35


def test_part_two() -> None:
    waypoints_4 = RainbowWaypoints("2026/day-2.test-4.txt")
    assert waypoints_4.max_distance() == 33
    waypoints_5 = RainbowWaypoints("2026/day-2.test-5.txt")
    assert waypoints_5.max_distance() == 55
    waypoints_6 = RainbowWaypoints("2026/day-2.test-6.txt")
    assert waypoints_6.max_distance() == 103
