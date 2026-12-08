from math import ceil, sqrt
from typing import Literal

from advent_of_code.data_loaders import load_file_as_lines


class NeutrinoCollector:
    def __init__(self, filename: str, *, offset: int = 0) -> None:
        for line in load_file_as_lines(filename):
            match line.split():
                case ["Seed:", seed]:
                    self.seed = seed
                case ["Password", "start:", start]:
                    self.start = int(start) + offset
                case ["Password", "length:", length]:
                    self.length = int(length)

    def build_string(self) -> str:
        password = self.seed
        for idx in range(self.start):
            password += password[idx - 1 : 2 * idx - 1][::-1]
            if len(password) > self.start + self.length:
                return password[self.start - 1 : self.start + self.length - 1]
        return ""

    def password(self, *, method: Literal["build", "search"]) -> str:
        if method == "build":
            return self.build_string()
        if method == "search":
            return "".join(
                self.search(idx) for idx in range(self.start, self.start + self.length)
            )
        msg = f"Method '{method}' not recognised"
        raise ValueError(msg)

    def search(self, letter_index: int) -> str:
        # If the 1-indexed letter index is within the seed then return it
        if letter_index <= len(self.seed):
            return self.seed[letter_index - 1]
        # Length after n_steps is: n_steps * (n_steps + 1) / 2 + len(seed)
        n_steps = ceil((sqrt(1 + 8 * (letter_index - len(self.seed))) - 1) / 2)
        # Index within the reversed 'n_steps' slice
        offset = (letter_index - 1 - len(self.seed)) - (n_steps * (n_steps - 1) // 2)
        # Index within the original 'n_steps' slice
        reversed_offset = n_steps - offset - 1
        return self.search(n_steps + reversed_offset)
