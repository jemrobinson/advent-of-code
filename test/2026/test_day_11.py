from advent_of_code.logistics_software import LogisticsSoftware


def test_part_one() -> None:
    software = LogisticsSoftware("2026/day-11.test.txt")
    assert software.find_location(2026) == 3545
