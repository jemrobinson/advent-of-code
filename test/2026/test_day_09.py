from advent_of_code.soft_serve_machine import SoftServeMachine


def test_part_one() -> None:
    machine = SoftServeMachine("2026/day-9.test-1.txt")
    assert machine.printing_time_unambiguous() == 290521
    machine = SoftServeMachine("2026/day-9.test-2.txt")
    assert machine.printing_time_unambiguous() == 50104
    machine = SoftServeMachine("2026/day-9.test-3.txt")
    assert machine.printing_time_unambiguous() == 1853455


def test_part_two() -> None:
    machine = SoftServeMachine("2026/day-9.test-1.txt")
    assert machine.printing_time_unambiguous() == 290521
