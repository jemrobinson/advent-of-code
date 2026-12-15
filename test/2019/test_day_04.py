from advent_of_code.password_validator import PasswordValidator


def test_part_one() -> None:
    validator = PasswordValidator()
    assert validator.is_adjacent_increasing("111111")
    assert not validator.is_adjacent_increasing("223450")
    assert not validator.is_adjacent_increasing("123789")


def test_part_two() -> None:
    validator = PasswordValidator()
    assert validator.is_adjacent_increasing_with_pair("112233")
    assert not validator.is_adjacent_increasing_with_pair("123444")
    assert validator.is_adjacent_increasing_with_pair("111122")
