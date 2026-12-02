from itertools import pairwise

from advent_of_code.data_loaders import load_file_as_lines


class RainbowWaypoints:
    def __init__(self, program_file: str) -> None:
        self.programs = [line.strip() for line in load_file_as_lines(program_file)]

    def distance(self, char_from: str, char_to: str) -> int:
        pattern = "roygbv" * 2
        from_idx = pattern.index(char_from)
        to_idx = pattern.index(char_to, from_idx + 1)
        return to_idx - from_idx

    def distances(self) -> list[int]:
        return [
            sum([self.distance(c_i, c_j) for c_i, c_j in pairwise("r" + program)])
            for program in self.programs
        ]
