from advent_of_code.fancy_microwave import FancyMicrowave


def test_part_one() -> None:
    microwave = FancyMicrowave("2026/day-5.test.txt")
    assert microwave.reachable_sum(n_button_presses=3) == 4268


def test_part_two() -> None:
    microwave = FancyMicrowave("2026/day-5.test.txt")
    assert microwave.reachable_sum(n_button_presses=None) == 35332647
