from itertools import pairwise

from advent_of_code.data_loaders import load_file_as_string


class RainbowWaypoints:
    def __init__(self, program_file: str) -> None:
        self.program = load_file_as_string(program_file).strip()

    def char_distance(self, char_from: str, char_to: str) -> int:
        pattern = "roygbv" * 2
        from_idx = pattern.index(char_from)
        to_idx = pattern.index(char_to, from_idx + 1)
        return to_idx - from_idx

    def distance(self, program: str | None = None) -> int:
        return sum(
            self.char_distance(c_i, c_j)
            for c_i, c_j in pairwise("r" + (program or self.program))
        )

    def max_distance(self) -> int:
        program = "".join([char * self.program.count(char) for char in "rvbgyo"])
        return self.distance(program)
