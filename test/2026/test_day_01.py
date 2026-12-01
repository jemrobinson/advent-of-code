from advent_of_code.id_counter import IDCounter


def test_part_one() -> None:
    counter = IDCounter("2026/day-1.test.txt")
    assert counter.most_common(n=3) == 186276


def test_part_two() -> None:
    counter = IDCounter("2026/day-1.test.txt")
    assert counter.least_common(n=3) == 193050
