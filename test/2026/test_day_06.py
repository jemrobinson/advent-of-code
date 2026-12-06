from advent_of_code.control_tower import ControlTower


def test_part_one() -> None:
    tower = ControlTower("2026/day-6.test.txt")
    assert tower.grid_centre() == 6
