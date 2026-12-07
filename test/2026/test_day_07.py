from advent_of_code.location_instructions import LocationInstructions


def test_part_one() -> None:
    locations = LocationInstructions("2026/day-7.test.txt")
    assert locations.coordinates("SHOVEL", method="naive") == (10185, 13797)


def test_part_two() -> None:
    locations = LocationInstructions("2026/day-7.test.txt")
    assert locations.coordinates("SHOVEL", method="linalg") == (10185, 13797)
