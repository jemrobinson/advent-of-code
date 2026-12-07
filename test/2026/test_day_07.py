from advent_of_code.location_instructions import LocationInstructions


def test_part_one() -> None:
    locations = LocationInstructions("2026/day-7.test.txt")
    assert locations.coordinates("SHOVEL") == (10185, 13797)
