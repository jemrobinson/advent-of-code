from advent_of_code.control_tower import ControlTower


def test_part_one() -> None:
    tower = ControlTower("2026/day-6.test.txt")
    assert tower.grid_centre() == 6


def test_part_two() -> None:
    tower = ControlTower("2026/day-6.test.txt")
    assert tower.find_coordinates(7, (11, 20), (10, 22), (12, 20)) == (12, 22)
