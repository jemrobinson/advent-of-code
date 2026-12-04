from advent_of_code.barcode_printer import BarcodePrinter


def test_part_one() -> None:
    printer = BarcodePrinter("2026/day-4.test.txt")
    assert printer.number_of_instructions() == 16


def test_part_two() -> None:
    assert True
