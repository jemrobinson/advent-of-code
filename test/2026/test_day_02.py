from advent_of_code.rainbow_waypoints import RainbowWaypoints


def test_part_one() -> None:
    waypoints = RainbowWaypoints("2026/day-2.test.txt")
    assert waypoints.distances() == [11, 30, 35]
