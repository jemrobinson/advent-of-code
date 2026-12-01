from collections import Counter
from functools import reduce
from operator import mul

from advent_of_code.data_loaders import load_file_as_lines


class IDCounter:
    def __init__(self, filename: str) -> None:
        self.ids = [int(line.strip()) for line in load_file_as_lines(filename)]

    def id_product(self, n: int) -> int:
        top_n = sorted(Counter(self.ids).items(), key=lambda x: x[1], reverse=True)[:n]
        return reduce(mul, [item[0] for item in top_n])
