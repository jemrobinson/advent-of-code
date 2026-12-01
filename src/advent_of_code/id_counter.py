from collections import Counter
from functools import cached_property, reduce
from operator import mul

from advent_of_code.data_loaders import load_file_as_lines


class IDCounter:
    def __init__(self, filename: str) -> None:
        self.ids = [int(line.strip()) for line in load_file_as_lines(filename)]

    @cached_property
    def id_counts(self) -> list[tuple[int, int]]:
        return sorted(Counter(self.ids).items(), key=lambda x: x[1])

    def least_common(self, n: int) -> int:
        return reduce(mul, [item[0] for item in self.id_counts[:n]])

    def most_common(self, n: int) -> int:
        return reduce(mul, [item[0] for item in self.id_counts[-n:]])
