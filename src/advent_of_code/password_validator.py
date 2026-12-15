from itertools import pairwise

from advent_of_code.data_loaders import load_file_as_string


class PasswordValidator:
    def __init__(self, filename: str | None = None) -> None:
        if filename is None:
            self.pwd_min = 0
            self.pwd_max = 999999
        else:
            self.pwd_min, self.pwd_max = map(
                int, load_file_as_string(filename).split("-")[:2]
            )

    @staticmethod
    def has_adjacent_digits(candidate: str) -> bool:
        return any(i == j for i, j in pairwise(candidate))

    @staticmethod
    def has_increasing_digits(candidate: str) -> bool:
        return all(i <= j for i, j in pairwise(candidate))

    @staticmethod
    def is_adjacent_increasing(candidate: str) -> bool:
        return PasswordValidator.has_adjacent_digits(
            candidate
        ) and PasswordValidator.has_increasing_digits(candidate)

    @staticmethod
    def is_adjacent_increasing_with_pair(candidate: str) -> bool:
        return PasswordValidator.has_increasing_digits(candidate) and any(
            candidate.count(digit) == 2  # noqa: PLR2004
            for digit in set(candidate)
        )

    def n_adjacent_increasing(self) -> int:
        return sum(
            1
            for candidate in range(self.pwd_min, self.pwd_max + 1)
            if self.is_adjacent_increasing(str(candidate))
        )

    def n_adjacent_increasing_with_pair(self) -> int:
        return sum(
            1
            for candidate in range(self.pwd_min, self.pwd_max + 1)
            if self.is_adjacent_increasing_with_pair(str(candidate))
        )
