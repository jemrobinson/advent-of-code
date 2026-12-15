from advent_of_code.intcode_computer import IntcodeComputer


def test_part_one() -> None:
    calculator_1 = IntcodeComputer("2019/day-2.test-1.txt")
    assert calculator_1.output_values() == [
        3500,
        9,
        10,
        70,
        2,
        3,
        11,
        0,
        99,
        30,
        40,
        50,
    ]
    calculator_2 = IntcodeComputer("2019/day-2.test-2.txt")
    assert calculator_2.output_values() == [2, 0, 0, 0, 99]
    calculator_3 = IntcodeComputer("2019/day-2.test-3.txt")
    assert calculator_3.output_values() == [2, 3, 0, 6, 99]
    calculator_4 = IntcodeComputer("2019/day-2.test-4.txt")
    assert calculator_4.output_values() == [2, 4, 4, 5, 99, 9801]
    calculator_5 = IntcodeComputer("2019/day-2.test-5.txt")
    assert calculator_5.output_values() == [30, 1, 1, 4, 2, 5, 6, 0, 99]
