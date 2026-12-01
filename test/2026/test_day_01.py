from advent_of_code.id_counter import IDCounter


def test_part_one() -> None:
    counter = IDCounter("2026/day-1.test.txt")
    assert counter.id_product(n=3) == 186276
