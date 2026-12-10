from advent_of_code.crystal_maze import CrystalMaze


def test_part_one() -> None:
    mazes = CrystalMaze("2026/day-10.test.txt")
    assert mazes.minimum_instructions() == 48384


def test_part_two() -> None:
    mazes = CrystalMaze("2026/day-10.test.txt")
    assert mazes.minimum_broadcast_instructions() == 21 * 16 * 34
