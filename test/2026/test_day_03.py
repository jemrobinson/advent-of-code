from advent_of_code.forest_grid import ForestGrid


def test_part_one() -> None:
    grid_1 = ForestGrid("2026/day-3.test-1-1.txt")
    assert grid_1.count_squares(aligned=True) == 1
    grid_2 = ForestGrid("2026/day-3.test-1-2.txt")
    assert grid_2.count_squares(aligned=True) == 1
    grid_3 = ForestGrid("2026/day-3.test-1-3.txt")
    assert grid_3.count_squares(aligned=True) == 1
    grid_4 = ForestGrid("2026/day-3.test-1-4.txt")
    assert grid_4.count_squares(aligned=True) == 1
    grid_5 = ForestGrid("2026/day-3.test-1-5.txt")
    assert grid_5.count_squares(aligned=True) == 2
    grid_6 = ForestGrid("2026/day-3.test-1-6.txt")
    assert grid_6.count_squares(aligned=True) == 2
    grid_7 = ForestGrid("2026/day-3.test-1-7.txt")
    assert grid_7.count_squares(aligned=True) == 2
    grid_8 = ForestGrid("2026/day-3.test-1-8.txt")
    assert grid_8.count_squares(aligned=True) == 2
    grid_9 = ForestGrid("2026/day-3.test-1-9.txt")
    assert grid_9.count_squares(aligned=True) == 5
    grid_10 = ForestGrid("2026/day-3.test-1-10.txt")
    assert grid_10.count_squares(aligned=True) == 30


def test_part_two() -> None:
    grid_1 = ForestGrid("2026/day-3.test-2-1.txt")
    assert grid_1.count_squares(aligned=False) == 1
    grid_2 = ForestGrid("2026/day-3.test-2-2.txt")
    assert grid_2.count_squares(aligned=False) == 1
    grid_3 = ForestGrid("2026/day-3.test-2-3.txt")
    assert grid_3.count_squares(aligned=False) == 1
    grid_4 = ForestGrid("2026/day-3.test-2-4.txt")
    assert grid_4.count_squares(aligned=False) == 1
    grid_5 = ForestGrid("2026/day-3.test-2-5.txt")
    assert grid_5.count_squares(aligned=False) == 6
    grid_6 = ForestGrid("2026/day-3.test-2-6.txt")
    assert grid_6.count_squares(aligned=False) == 6
    grid_7 = ForestGrid("2026/day-3.test-2-7.txt")
    assert grid_7.count_squares(aligned=False) == 5
    grid_8 = ForestGrid("2026/day-3.test-2-8.txt")
    assert grid_8.count_squares(aligned=False) == 196
