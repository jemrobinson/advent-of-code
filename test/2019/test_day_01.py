from advent_of_code.fuel_calculator import FuelCalculator


def test_part_one() -> None:
    calculator = FuelCalculator("2019/day-1.test.txt")
    assert calculator.total_fuel(compounded=False) == 2 + 2 + 654 + 33583


def test_part_two() -> None:
    calculator = FuelCalculator("2019/day-1.test.txt")
    assert calculator.total_fuel(compounded=True) == 2 + 2 + 966 + 50346
