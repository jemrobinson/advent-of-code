from advent_of_code.barcode_printer import BarcodePrinter


def test_part_one() -> None:
    printer = BarcodePrinter("2026/day-4.test-1.txt")
    assert printer.number_of_instructions(ignore_newlines=False) == 16


def test_part_two() -> None:
    printer = BarcodePrinter("2026/day-4.test-2.txt")
    assert printer.number_of_instructions(ignore_newlines=True) == 16
