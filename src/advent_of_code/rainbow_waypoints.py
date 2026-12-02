from itertools import pairwise

from advent_of_code.data_loaders import load_file_as_string


class RainbowWaypoints:
    def __init__(self, program_file: str) -> None:
        self.program = load_file_as_string(program_file).strip()
        self.chars = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    def char_distance(self, c_i: str, c_j: str) -> int:
        return (self.chars[c_j] - self.chars[c_i]) % len(self.chars) or len(self.chars)

    def distance(self, program: str | None = None) -> int:
        return sum(
            self.char_distance(c_i, c_j)
            for c_i, c_j in pairwise("r" + (program or self.program))
        )

    def max_distance(self) -> int:
        program = "".join([char * self.program.count(char) for char in "rvbgyo"])
        return self.distance(program)
