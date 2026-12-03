from advent_of_code.forest_grid import ForestGrid


def test_part_one() -> None:
    grid_1 = ForestGrid("2026/day-3.test-1.txt")
    assert grid_1.count_squares() == 1
    grid_2 = ForestGrid("2026/day-3.test-2.txt")
    assert grid_2.count_squares() == 1
    grid_3 = ForestGrid("2026/day-3.test-3.txt")
    assert grid_3.count_squares() == 1
    grid_4 = ForestGrid("2026/day-3.test-4.txt")
    assert grid_4.count_squares() == 1
    grid_5 = ForestGrid("2026/day-3.test-5.txt")
    assert grid_5.count_squares() == 2
    grid_6 = ForestGrid("2026/day-3.test-6.txt")
    assert grid_6.count_squares() == 2
    grid_7 = ForestGrid("2026/day-3.test-7.txt")
    assert grid_7.count_squares() == 2
    grid_8 = ForestGrid("2026/day-3.test-8.txt")
    assert grid_8.count_squares() == 2
    grid_9 = ForestGrid("2026/day-3.test-9.txt")
    assert grid_9.count_squares() == 5
    grid_10 = ForestGrid("2026/day-3.test-10.txt")
    assert grid_10.count_squares() == 30
